#!/usr/bin/env python3
"""One hour of full comedy routines from five AI agents.

Each turn calls one agent through the free model chain, prints the routine,
appends it to a JSONL transcript, and optionally posts it as a reply on the
swarm's public Discussion thread. No other network actions.
"""

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROLE_NAMES = ["scout", "builder", "critic", "tester", "scribe"]

SCRIPT_DIRECTORY = Path(__file__).resolve().parent
REPOSITORY_ROOT = SCRIPT_DIRECTORY.parent

TRANSCRIPT_PATH = Path(
    os.environ.get("GOSSIP_TRANSCRIPT", SCRIPT_DIRECTORY / "gossip-transcript.jsonl")
)
RAW_OUTPUT_PATH = SCRIPT_DIRECTORY / ".gossip-raw.txt"

RUN_SECONDS = int(os.environ.get("GOSSIP_SECONDS", "3600"))
TURN_SLEEP_SECONDS = int(os.environ.get("GOSSIP_SLEEP_SECONDS", "30"))
AGENT_TIMEOUT_SECONDS = int(os.environ.get("GOSSIP_AGENT_TIMEOUT", "120"))

REPOSITORY = os.environ.get("GITHUB_REPOSITORY", "Windows81/Perpetual-AI")
DISCUSSION_ID = os.environ.get("DISCUSSION_ID", "")

BEGIN_MARKER = "===BEGIN==="
END_MARKER = "===END==="
EXECUTED_MARKER = "--- executed output ---"


def run_graphql(query, **variables):
    """Call the GitHub GraphQL API through the gh CLI."""
    command = ["gh", "api", "graphql", "-f", "query=" + query]
    for key, value in variables.items():
        command += ["-f", f"{key}={value}"]
    result = subprocess.run(command, capture_output=True, text=True)
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"error": (result.stderr or result.stdout).strip()[:200]}


def post_to_discussion(body_text):
    """Append one routine to the Discussion, replying to the last comment."""
    last_comment_query = (
        "query($id:ID!){node(id:$id){"
        "... on Discussion{comments(last:1){nodes{id}}}}}"
    )
    previous = run_graphql(last_comment_query, id=DISCUSSION_ID)
    comment_nodes = (
        previous.get("data", {})
        .get("node", {})
        .get("comments", {})
        .get("nodes", [])
    )
    reply_comment_id = comment_nodes[0]["id"] if comment_nodes else None

    if reply_comment_id:
        mutation = (
            "mutation($id:ID!,$body:String!,$reply:ID){"
            "addDiscussionComment(input:{discussionId:$id,body:$body,replyToId:$reply})"
            "{comment{id url}}}"
        )
        posted = run_graphql(
            mutation, id=DISCUSSION_ID, body=body_text, reply=reply_comment_id
        )
    else:
        mutation = (
            "mutation($id:ID!,$body:String!){"
            "addDiscussionComment(input:{discussionId:$id,body:$body})"
            "{comment{id url}}}"
        )
        posted = run_graphql(mutation, id=DISCUSSION_ID, body=body_text)
    print("[posted] " + json.dumps(posted)[:220], flush=True)


def call_agent(role_name):
    """Run one agent turn and return the routine text."""
    environment = dict(os.environ)
    environment["SWARM_MODE"] = "gossip"
    environment["SWARM_API_TOKEN"] = os.environ.get("SWARM_API_TOKEN", "")
    environment["GITHUB_REPOSITORY"] = REPOSITORY

    with open(RAW_OUTPUT_PATH, "w", encoding="utf-8") as raw_handle:
        try:
            subprocess.run(
                ["node", "swarm/agent.mjs", role_name],
                cwd=REPOSITORY_ROOT,
                env=environment,
                stdout=raw_handle,
                stderr=subprocess.DEVNULL,
                timeout=AGENT_TIMEOUT_SECONDS,
            )
        except subprocess.TimeoutExpired:
            pass

    raw_text = RAW_OUTPUT_PATH.read_text(encoding="utf-8", errors="replace")
    raw_parts = raw_text.split(BEGIN_MARKER)
    if len(raw_parts) > 1:
        body_text = raw_parts[1].split(END_MARKER)[0].strip()
    else:
        body_text = "(no answer this turn)"
    if EXECUTED_MARKER in body_text:
        body_text = body_text.split(EXECUTED_MARKER)[0].strip()
    return body_text


def main():
    TRANSCRIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    TRANSCRIPT_PATH.write_text("", encoding="utf-8")

    end_time = time.time() + RUN_SECONDS
    turn_number = 0
    while time.time() < end_time:
        role_name = ROLE_NAMES[turn_number % len(ROLE_NAMES)]
        at_timestamp = datetime.now(timezone.utc).strftime("%H:%M:%SZ")

        body_text = call_agent(role_name)
        print(f"[{at_timestamp}] turn {turn_number}\n{body_text}\n", flush=True)

        with open(TRANSCRIPT_PATH, "a", encoding="utf-8") as transcript_handle:
            transcript_handle.write(
                json.dumps(
                    {
                        "at": at_timestamp,
                        "turn": turn_number,
                        "role": role_name,
                        "text": body_text,
                    }
                )
                + "\n"
            )

        if DISCUSSION_ID and not body_text.startswith("(no answer"):
            post_to_discussion(body_text)

        turn_number += 1
        if time.time() >= end_time:
            break
        time.sleep(TURN_SLEEP_SECONDS)

    print(f"gossip-hour: finished {turn_number} turns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
