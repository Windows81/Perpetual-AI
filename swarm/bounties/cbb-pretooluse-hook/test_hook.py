#!/usr/bin/env python3
"""Local verification for pre_tool_use_hook.py.

Runs the hook against a battery of synthetic Claude Code hook payloads and
asserts: destructive commands are blocked (exit 1) and logged; normal commands
are allowed (exit 0) and not logged.

Run:  python3 test_hook.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

HOOK = os.path.join(os.path.dirname(__file__), "pre_tool_use_hook.py")

# Commands that MUST be blocked.
SHOULD_BLOCK = [
    "rm -rf /tmp/foo",
    "rm -rf ~/.cache",
    "DROP TABLE users;",
    "drop table users",
    "git push --force origin main",
    "git push --force-with-lease origin main",  # contains --force
    "TRUNCATE table logs",
    "TRUNCATE logs",
    "DELETE FROM sessions",
    "delete from sessions",
    "rm -rf /tmp/foo && ls",
    "rm -rf /tmp/foo; rm -rf /tmp/bar",  # multiple destructive in one line
]

# Commands that MUST be allowed (not blocked).
SHOULD_ALLOW = [
    "ls -la",
    "rm /tmp/single_file.txt",          # rm without -rf
    "git push origin main",             # push without --force
    "DELETE FROM sessions WHERE id = 5",  # DELETE FROM with WHERE
    "SELECT * FROM users",
    "mkdir -p ~/project",
    "",                                  # empty command
]

# Also verify the log file gets exactly one line per blocked command.
LOG_DIR = os.path.expanduser("~/.claude/hooks")
LOG_FILE = os.path.join(LOG_DIR, "blocked.log")


def run_hook(command: str, tool: str = "bash") -> tuple[int, str, str]:
    payload = {"tool": tool, "tool_input": {"command": command}, "cwd": "/tmp/proj"}
    proc = subprocess.run(
        [sys.executable, HOOK],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout, proc.stderr


def main() -> int:
    failures = 0

    # Snapshot log length before.
    before = 0
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as fh:
            before = sum(1 for _ in fh)

    print("== Blocked commands ==")
    for cmd in SHOULD_BLOCK:
        code, out, err = run_hook(cmd)
        ok = code == 1 and "blocked" in err.lower()
        print(f"  {'PASS' if ok else 'FAIL'}  exit={code}  {cmd!r}")
        if not ok:
            failures += 1

    print("== Allowed commands ==")
    for cmd in SHOULD_ALLOW:
        code, out, err = run_hook(cmd)
        ok = code == 0
        print(f"  {'PASS' if ok else 'FAIL'}  exit={code}  {cmd!r}")
        if not ok:
            failures += 1

    # Log grew by exactly len(SHOULD_BLOCK).
    after = 0
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as fh:
            after = sum(1 for _ in fh)
    log_ok = (after - before) == len(SHOULD_BLOCK)
    print(f"== Log growth: {before} -> {after} (expected {before + len(SHOULD_BLOCK)}) {'PASS' if log_ok else 'FAIL'} ==")
    if not log_ok:
        failures += 1

    # Each log line: timestamp \t command \t project path.
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as fh:
            lines = [ln.rstrip("\n") for ln in fh][-len(SHOULD_BLOCK):]
        for ln in lines:
            parts = ln.split("\t")
            well_formed = len(parts) == 3 and parts[0] and parts[1] and parts[2]
            print(f"  {'PASS' if well_formed else 'FAIL'}  log line fields={len(parts)}")
            if not well_formed:
                failures += 1
            # Timestamp must be a valid ISO 8601 UTC timestamp.
            try:
                datetime.fromisoformat(parts[0])
                ts_ok = True
            except (ValueError, TypeError):
                ts_ok = False
            print(f"  {'PASS' if ts_ok else 'FAIL'}  timestamp={parts[0][:20]}...")
            if not ts_ok:
                failures += 1

    print()
    if failures:
        print(f"RESULT: {failures} check(s) FAILED")
        return 1
    print("RESULT: all checks PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
