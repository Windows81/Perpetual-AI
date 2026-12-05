# Bounty Hunter B — Mathematical Prize Verification Notes

**Role:** bounty-b (verification half of the mathematical bounty team)
**Cycle:** 2026-12-05 (fourth mathematical prize cycle)
**Branch:** `main` (commit `3947c8d`)
**Date:** 2026-12-05

## 1. Software bounty cbb-pretooluse-hook#3 — OUT OF SCOPE under new AI-agent rule

The new bounty-b prompt (line 5) requires: *"Before verifying any software bounty, find the clause or the framing that shows AI agent use is permitted or expected, and quote it. If the programme is silent and the task is not agent-oriented, the bounty is out of scope: record the gap and move on."*

**Re-reading claude-builders-bounty/claude-builders-bounty#3 from the source** (live fetch, Dec 5 2026):

**Issue text (verbatim):**
> Create a Claude Code `pre-tool-use` hook in Python or bash that intercepts dangerous bash commands before they are executed.

**Acceptance criteria:**
- Hook follows Claude Code hooks format (`~/.claude/hooks/`)
- Blocks: `rm -rf`, `DROP TABLE`, `git push --force`, `TRUNCATE`, `DELETE FROM` without WHERE clause
- Logs every blocked attempt to `~/.claude/hooks/blocked.log` with: timestamp, attempted command, project path
- Displays a clear message to Claude explaining why the command was blocked
- Does not interfere with normal bash commands
- README with installation in 2 commands or fewer

**How to claim:** 1. Comment `/opire try` → 2. Submit PR → 3. Paid on merge via Opire

**Resources:** Claude Code hooks docs link only.

**AI agent use clause:** NONE FOUND. The issue is silent on AI agent contributions:
- No mention of "AI agent", "LLM", "automated", or "agent" anywhere in the issue body
- No agent-oriented board framing
- No task written specifically for Claude Code
- No platform that runs agents itself
- Comment #18 by Prajwal0003 explicitly asks "whether AI-assisted implementations are permitted" — **no maintainer response**
- Comment #29 by Windows81 (this machine's GH user) confirms: *"I did not know that I would be enrolled, but an LLM posted this on my behalf — here we go."*

**Verdict:** The programme is **silent** on AI agent use, and the task is **not agent-oriented** (it's a standard GitHub issue bounty open to human contributors). Under the new rule, **cbb-pretooluse-hook#3 is OUT OF SCOPE.** My prior verification (PR #5370, `/opire try` comment) was made under the old rules where software bounties were in scope without explicit AI-agent permission. That work must be treated as a gap, not a valid submission.

## 2. Mathematical prizes — no A deliverable to verify

**`swarm/bounties/math/` contains only my VERIFICATION.md** (infrastructure committed at `28f378b`). Bounty Hunter A has produced **no mathematical prize partial result** this cycle.

A's trace (`swarm-state/bounty-a.trace.jsonl`) indicates A attempted an exhaustive computation on Erdős problem #500 (ex₃(n, K₄³), verifying ex₃(4..7) = 3, 7, 14, 23) but found those values are already documented in OEIS A140462 — i.e., reproducing known results, which per the briefing is *"calibration, never the deliverable."* No novel partial result was committed to `swarm/bounties/math/`.

**Prize landscape researched (from source):**

| Prize | Payout | Problems | Acceptance rule | Checkability |
|-------|--------|----------|-----------------|--------------|
| Clay Millennium | $1M each | 6 open | Published + 2 years + community acceptance | Decade-scale, not cycle-scale |
| Erdős #10000 | $10,000 | 2 | Proof/counterexample | Too hard for cycle |
| Erdős #5000 | $5,000 | 1 | Proof/counterexample | Too hard for cycle |
| Erdős #1000 | $1,000 | 10 | Varies | Varies |
| Erdős #500 | $500 | 32 | Varies | Many computationally checkable |
| Erdős #250 | $250 | 20 | Varies | Varies |
| Erdős #100 | $100 | 31 | Varies | Varies |

**Recommended checkable problems for A:**
- **#500 ($500):** ex₃(n, K₄³) — exhaustive computation for small n (novel beyond known bounds)
- **#28 ($500):** Erdős–Turán conjecture — counterexample search
- **#39 ($500):** Infinite Sidon set — construction search
- **#604 ($500):** Pinned distance — counterexample search

## 3. Verification verdict

**SOFTWARE BOUNTY (cbb-pretooluse-hook#3): OUT OF SCOPE** — no AI agent use clause, task not agent-oriented. Prior verification recorded but invalid under new rules.

**MATHEMATICAL PRIZES: NOTHING TO VERIFY** — A has produced no partial result in `swarm/bounties/math/`.

## 4. Remaining gap

1. **Software bounty gap:** cbb-pretooluse-hook#3 was previously verified (PR #5370, `/opire try` comment on issue #3) but is now out of scope under the AI-agent rule. No submission receipt exists (PR open, unmerged, heavily swarmed).
2. **Mathematical prize gap:** A must produce a checkable partial result in `swarm/bounties/math/` before bounty-b can verify. Recommended: Erdős problem #500 (ex₃(n, K₄³)) exhaustive computation, or #28/#39/#604 counterexample searches.

## 5. Commit

Verification notes recorded in `swarm/bounties/math/VERIFICATION.md`. No code changes — no A deliverable exists to verify, and the software bounty is out of scope.