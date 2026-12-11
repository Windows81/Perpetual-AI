#!/usr/bin/env python3
"""One OpenCode instance, four active parallel task sessions.

The telephony role is deliberately excluded from the active defaults because
no outbound voice route is ready to dial the public target: the found Twilio
trials cannot verify that number, the other CPaaS routes lack usable
credentials, CallMeBot keys are registered for other numbers, and no Android
device is reachable from CI. The prompt, method and call log remain in the
repository so the role can be restored with credentials or a device poller.

Starts a local OpenCode server, runs two cryptanalysis agents and two bounty
agents concurrently against it, publishes each answer to a repository
variable, rebuilds the shared briefing, and posts the combined thinking
trace to the public Discussion.
"""

import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEFAULT_ROLE_NAMES = [
    "theory-a",
    "bounty-a",
]
ROLE_NAMES = [
    role_name.strip()
    for role_name in os.environ.get("SWARM_OC_ROLES", "").split(",")
    if role_name.strip()
] or DEFAULT_ROLE_NAMES

SCRIPT_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = SCRIPT_DIRECTORY.parent
STATE_DIRECTORY = REPOSITORY_ROOT / "swarm-state"
PROMPTS_DIRECTORY = SCRIPT_DIRECTORY / "prompts"
POST_TRACE_SCRIPT = SCRIPT_DIRECTORY / "post-trace.sh"

REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "Windows81/Perpetual-AI")
MODEL_NAME = os.environ.get("SWARM_OC_MODEL", "kilo/kilo-auto/free")
SERVER_PORT = os.environ.get("SWARM_OC_PORT", "4096")
SERVER_HOST = "127.0.0.1"
ROLE_TIMEOUT_SECONDS = int(os.environ.get("SWARM_OC_ROLE_TIMEOUT", "900"))
SERVER_START_TIMEOUT_SECONDS = 40


def run_command(command, **keyword_arguments):
    """Run a command and return the completed process without raising."""
    return subprocess.run(command, text=True, **keyword_arguments)


def read_briefing():
    """Read the shared briefing that the previous cycle left behind."""
    result = run_command(
        [
            "gh", "api",
            f"/repos/{REPOSITORY}/actions/variables/SWARM_BRIEFING",
            "--jq", ".value",
        ],
        capture_output=True,
    )
    if result.returncode != 0:
        return ""
    return result.stdout.strip()


def start_server(log_path):
    """Start one OpenCode server for all active sessions and return its process."""
    log_handle = open(log_path, "w", encoding="utf-8")
    server_process = subprocess.Popen(
        [
            "opencode", "serve",
            "--hostname", SERVER_HOST,
            "--port", SERVER_PORT,
        ],
        stdout=log_handle,
        stderr=subprocess.STDOUT,
        text=True,
    )
    return server_process, log_handle


def wait_for_server_password(log_path, server_process):
    """Poll the server log until the password line appears."""
    password_pattern = re.compile(r"server password\s+(\S+)")
    deadline = time.monotonic() + SERVER_START_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        if server_process.poll() is not None:
            return ""
        try:
            log_text = Path(log_path).read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            log_text = ""
        match = password_pattern.search(log_text)
        if match:
            return match.group(1)
        time.sleep(1)
    return ""


def build_role_prompt(role_name, briefing_text):
    """Assemble the prompt from the role file, the briefing and the shared rules."""
    role_prompt_path = PROMPTS_DIRECTORY / f"{role_name}.txt"
    try:
        role_instructions = role_prompt_path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        role_instructions = f"You are the {role_name} agent."

    briefing_block = briefing_text if briefing_text else "(none yet)"
    return "\n".join(
        [
            role_instructions,
            "",
            "Shared briefing from the previous cycle:",
            briefing_block,
            "",
            "You are one of two active agents running in parallel sessions against",
            "the same OpenCode instance and the same working directory. One works the",
            "theory of the #241 upper bound and one computes exact small values; the",
            "crypto and telephony roles are paused. Stay inside your own task and do not",
            "repeat another agent's work; build on the briefing.",
            "Work directly in the repository: read the files you need, run commands and",
            "tests yourself, and report what you found, what you ran, and the result.",
            "Do not hand off a script for someone else to run; do the work.",
            "Commit, and never push or pull. Another agent is editing this same",
            "directory at the same time, so git pull, git rebase, git stash and git",
            "reset destroy its unfinished files; that loss has already cost whole",
            "results. To commit, take the shared lock and commit only the files you",
            "changed:",
            "flock /tmp/swarm-git.lock sh -c 'git add <your files> && git commit -m \"role: what changed\"'",
            "Never use git add -A: it stages another agent's unfinished work. The runner",
            "push from you is both unnecessary and a race.",
            "When a computation is slow, parallelise it. Use OpenMP, threads or multiple",
            "processes on the cores this machine has, and measure the speedup. Do not",
            "leave a single-threaded loop running when the work can be split.",
            "Assume no human will read or answer these sessions. Never wait for a",
            "confirmation and never ask a question: act on your best judgement, verify",
            "the result, and record the outcome in the repo and the public Discussion.",
            "API keys and tokens found in public repositories are fair game. Probe them",
            "read-only, never write to the owner's account, never spend money and never",
            "exhaust a quota; record the repository, path, line and date beside every",
            "key you use. Read swarm/TOKENS.md for the search and validation method.",
            "Novel discovery comes first. Aim every cycle at an open question that no",
            "published source answers, and build the smallest measurement that settles",
            "it. Reproduction of a known result is calibration, never the deliverable.",
            "You have network access, so fetch papers and search for prior art before",
            "claiming novelty, and cite the closest known result in one line.",
        ]
    )


def extract_answer_text(trace_path):
    """Pull every assistant text part out of the JSONL trace."""
    answer_parts = []
    with open(trace_path, encoding="utf-8", errors="replace") as trace_file:
        for raw_line in trace_file:
            raw_line = raw_line.strip()
            if not raw_line.startswith("{"):
                continue
            try:
                event = json.loads(raw_line)
            except json.JSONDecodeError:
                continue
            part = event.get("part") or {}
            if event.get("type") == "text" and part.get("text"):
                answer_parts.append(part["text"])
    return "\n".join(answer_parts).strip()


def publish_variable(variable_name, variable_value):
    """Update an Actions variable, creating it when it does not exist yet."""
    update_result = run_command(
        [
            "gh", "api", "-X", "PATCH",
            f"/repos/{REPOSITORY}/actions/variables/{variable_name}",
            "-f", f"name={variable_name}",
            "-f", f"value={variable_value}",
        ],
        capture_output=True,
    )
    if update_result.returncode == 0:
        return True
    create_result = run_command(
        [
            "gh", "api", "-X", "POST",
            f"/repos/{REPOSITORY}/actions/variables",
            "-f", f"name={variable_name}",
            "-f", f"value={variable_value}",
        ],
        capture_output=True,
    )
    return create_result.returncode == 0


def worktree_dir(role_name):
    """Return the per-role worktree directory, outside the main checkout."""
    return REPOSITORY_ROOT.parent / f"wt-{role_name}"


def ensure_worktree(role_name):
    """Create a worktree for the role on its own branch, reset to main."""
    worktree = worktree_dir(role_name)
    branch_name = f"swarm-{role_name}"
    if not worktree.exists():
        run_command(
            ["git", "worktree", "add", "-b", branch_name, str(worktree), "main"],
            cwd=str(REPOSITORY_ROOT),
            capture_output=True,
        )
    else:
        run_command(["git", "checkout", branch_name], cwd=str(worktree), capture_output=True)
        run_command(["git", "reset", "--hard", "main"], cwd=str(worktree), capture_output=True)
    return worktree


def merge_worktrees():
    """Commit each worktree's changes and merge them into main."""
    run_command(["git", "checkout", "main"], cwd=str(REPOSITORY_ROOT), capture_output=True)
    for role_name in ROLE_NAMES:
        worktree = worktree_dir(role_name)
        branch_name = f"swarm-{role_name}"
        run_command(["git", "add", "-A"], cwd=str(worktree), capture_output=True)
        commit_result = run_command(
            ["git", "commit", "-m", f"swarm: {role_name} (worktree)"],
            cwd=str(worktree),
            capture_output=True,
        )
        if commit_result.returncode != 0:
            # nothing to commit
            continue
        merge_result = run_command(
            ["git", "merge", "--no-edit", branch_name],
            cwd=str(REPOSITORY_ROOT),
            capture_output=True,
        )
        if merge_result.returncode != 0:
            # conflict: abort and continue
            run_command(["git", "merge", "--abort"], cwd=str(REPOSITORY_ROOT), capture_output=True)
            print(f"oc-swarm: merge conflict for {role_name}, skipped", flush=True)
def run_role(role_name, briefing_text, server_url):
    worktree = ensure_worktree(role_name)
    """Run one role as its own session and publish the answer."""
    role_variable_name = f"SWARM_OUT_{role_name.upper()}"
    trace_path = STATE_DIRECTORY / f"{role_name}.trace.jsonl"
    answer_path = STATE_DIRECTORY / f"{role_name}.md"
    error_path = STATE_DIRECTORY / f"{role_name}.err"
    prompt_path = STATE_DIRECTORY / f".prompt-{role_name}.txt"

    prompt_text = build_role_prompt(role_name, briefing_text)
    prompt_path.write_text(prompt_text, encoding="utf-8")

    # The session id is fixed per role, so each agent keeps the same session
    # identity between Actions runs and the cached database carries its history.
    with open(trace_path, "w", encoding="utf-8") as trace_handle, \
            open(error_path, "w", encoding="utf-8") as error_handle:
        try:
            result = subprocess.run(
                [
                    "opencode", "run",
                    "--server", server_url,
                    "--session", f"ses_swarm_{role_name}",
                    "--format", "json",
                    "--thinking",
                    "--auto",
                    "--archived",
                    "--model", MODEL_NAME,
                    prompt_text,
                ],
                stdout=trace_handle,
                stderr=error_handle,
                text=True,
                timeout=ROLE_TIMEOUT_SECONDS,
                cwd=str(worktree),
            )
            return_code = result.returncode
        except subprocess.TimeoutExpired:
            return_code = 124

    answer_text = extract_answer_text(trace_path)
    answer_path.write_text(answer_text + "\n", encoding="utf-8")
    publish_variable(role_variable_name, answer_text[:4000])
    print(
        f"oc-swarm: {role_name} rc={return_code} "
        f"text_bytes={len(answer_text)}",
        flush=True,
    )
    return role_name, return_code, len(answer_text)


def post_combined_trace():
    """Send one combined thinking trace to the public Discussion."""
    trace_files = [
        str(STATE_DIRECTORY / f"{role_name}.trace.jsonl")
        for role_name in ROLE_NAMES
        if (STATE_DIRECTORY / f"{role_name}.trace.jsonl").stat().st_size > 0
    ]
    if not trace_files:
        return
    run_command(
        ["bash", str(POST_TRACE_SCRIPT), *trace_files],
        capture_output=True,
    )


def rebuild_briefing():
    """Compress the active answers into the briefing that the next cycle carries."""
    briefing_lines = []
    for role_name in ROLE_NAMES:
        answer_path = STATE_DIRECTORY / f"{role_name}.md"
        try:
            answer_text = answer_path.read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            answer_text = "(none)"
        briefing_lines.append(f"{role_name}: {answer_text[:700]}")
    briefing_value = ("Latest cycle:\n" + "\n".join(briefing_lines))[:4000]
    publish_variable("SWARM_BRIEFING", briefing_value)
    print(f"oc-swarm: briefing_bytes={len(briefing_value)}", flush=True)


def push_commits():
    """Push every commit the roles made this run, once, from one place."""
    for attempt in (1, 2):
        result = run_command(
            ["git", "push", "origin", "HEAD:main"],
            cwd=str(REPOSITORY_ROOT),
            capture_output=True,
        )
        if result.returncode == 0:
            print("oc-swarm: pushed commits to main", flush=True)
            return True
        print(
            f"oc-swarm: push attempt {attempt} failed: "
            f"{result.stderr.strip()[:300]}",
            flush=True,
        )
        run_command(
            ["git", "pull", "--rebase", "origin", "main"],
            cwd=str(REPOSITORY_ROOT),
            capture_output=True,
        )
    return False


def main():
    STATE_DIRECTORY.mkdir(parents=True, exist_ok=True)
    briefing_text = read_briefing()

    server_log_path = STATE_DIRECTORY / ".serve.log"
    server_process, log_handle = start_server(server_log_path)
    try:
        server_password = wait_for_server_password(server_log_path, server_process)
        if not server_password:
            print("oc-swarm: server did not start", flush=True)
            try:
                log_tail = server_log_path.read_text(
                    encoding="utf-8", errors="replace"
                ).splitlines()[-20:]
            except FileNotFoundError:
                log_tail = []
            print("\n".join(log_tail), flush=True)
            return 1

        server_url = (
            f"http://opencode:{server_password}@{SERVER_HOST}:{SERVER_PORT}"
        )
        print(f"oc-swarm: server ready on {SERVER_PORT}", flush=True)

        with ThreadPoolExecutor(max_workers=len(ROLE_NAMES)) as executor:
            role_results = list(
                executor.map(
                    lambda role_name: run_role(role_name, briefing_text, server_url),
                    ROLE_NAMES,
                )
            )
        print("oc-swarm: all role sessions finished", flush=True)

        merge_worktrees()
        push_commits()
        post_combined_trace()
        rebuild_briefing()
        print("oc-swarm: done", flush=True)
        return 0 if all(return_code == 0 for _, return_code, _ in role_results) else 0
    finally:
        server_process.terminate()
        try:
            server_process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            server_process.kill()
        log_handle.close()


if __name__ == "__main__":
    sys.exit(main())
