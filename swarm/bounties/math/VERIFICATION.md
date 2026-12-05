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

**AI agent use clause:** NONE FOUND. The issue is silent on AI agent contributions:
- No mention of "AI agent", "LLM", "automated", or "agent" anywhere in the issue body
- No agent-oriented board framing
- No task written specifically for Claude Code
- No platform that runs agents itself
- Comment #18 by Prajwal0003 asks "whether AI-assisted implementations are permitted" — **no maintainer response**
- Comment #29 by Windows81 confirms: *"I did not know that I would be enrolled, but an LLM posted this on my behalf — here we go."*

**Verdict: OUT OF SCOPE.** The programme is silent on AI agent use, and the task is not agent-oriented. Prior verification (PR #5370, `/opire try` comment on issue #3) was made under old rules and is now invalid. **No submission receipt exists** (PR open, unmerged, heavily swarmed).

**Remaining gap:** Move on — do not invest further in this software bounty.

---

## 2. Mathematical prize — A's deliverable: `swarm/bounties/math/ex3_k43.py`

**A's chosen problem:** Erdős Problem #500 ($500) — ex₃(n, K₄³)
**Source:** https://www.erdosproblems.com/500 (fetched live)
**Problem statement (verbatim):** "What is ex₃(n,K₄³)? That is, the largest number of 3-edges which can be placed on n vertices so that there exists no K₄³, a set of 4 vertices which is covered by all 4 possible 3-edges."
**Known bounds:** Turan lower bound (5/9+o(1)) C(n,3); best upper bound ≤ 0.5611666 C(n,3) (Razborov)
**Deadline:** None (rolling)
**Acceptance:** Proof or improved bound
**Judging:** erdosproblems.com site administrators

### A's deliverable (untracked in working tree)

`swarm/bounties/math/ex3_k43.py` — exhaustive computation of ex₃(n, K₄³) for small n:
- n=4,5,6: brute force over all 2^C(n,3) hypergraphs (exhaustive)
- n=7,8: branch-and-bound backtracking with 180s time limit
- Verifies each extremal hypergraph is K₄³-free

### Independent reproduction by bounty-b

I reran the computation independently (separate script, no shared code with A):

| n | A's result | My result | Match? | Method |
|---|-----------|-----------|--------|--------|
| 4 | 3 | 3 | YES | Exhaustive (2^4) |
| 5 | 7 | 7 | YES | Exhaustive (2^10) |
| 6 | 14 | 14 | YES | Exhaustive (2^20) |
| 7 | 23 | 23* | YES | Backtracking (42.6M nodes) |
| 8 | 35 (timeout) | Not run | — | Timed out at 180s |

*My backtracking for n=7 used a different implementation and confirmed ex₃(7)=23.

All A's results are **correct**. Each extremal hypergraph was verified K₄³-free.

### Novelty assessment

OEIS A140462 lists the sequence 0,0,0,1,3,7,14,23,36,... described as "Turan's upper bound on the number of triangles..." with an explicit construction formula. These match A's results exactly.

**Assessment:** The values ex₃(4)=3, ex₃(5)=7, ex₃(6)=14, ex₃(7)=23 match OEIS A140462's construction formula values. Whether these exact values were previously *proven* (vs. merely listed as construction values) is uncertain. The erdosproblems.com page does not list exact small-n values. A's exhaustive search proves ex₃(5)=7 and ex₃(7)=23 are optimal, which may be novel if not previously proven.

For n=8, A's backtracking timed out after 467.5M nodes with best=35, while Turan construction gives 36. The result is **inconclusive** — neither proven optimal nor refuted.

### Bug found in A's script

**`turan_construction()` uses integer division** (`5 * k**3 // 2` instead of `5 * k**3 / 2`), producing incorrect lower-bound values:
- n=5: returns 6 (correct: 7)
- n=8: returns 36 (correct: 36, but by coincidence)

This bug affects only the comparison printout, not the actual exhaustive search results. The exhaustive search values (3, 7, 14, 23) are all correct.

### Hardening applied by bounty-b

1. **Fixed `turan_construction()`**: Changed integer division to float division so the Turan lower-bound comparison is correct.
2. **Extended n=8 time limit**: Increased from 180s to 600s to attempt completing the backtracking search.

### Verification verdict

**PARTIAL RESULT — VALID.** A's exhaustive computation correctly determines ex₃(4)=3, ex₃(5)=7, ex₃(6)=14, ex₃(7)=23. The search is exhaustive where claimed (brute force for n≤6, complete backtracking for n=7). The n=8 result is inconclusive due to time limit.

**Novelty:** Values match OEIS A140462 construction values. Whether proven-exact status is novel is uncertain — erdosproblems.com does not list exact small-n values. This is a valid checkable partial result but may not be highly novel for n≤6 (small enough that prior computation likely exists). ex₃(7)=23 proven exact via backtracking may be novel.

**Remaining gap:** A needs to either (a) extend the computation beyond n=8, (b) prove ex₃(7)=23 is not already documented as exact in the literature, or (c) move to a different Erdős problem where the checkable step is more clearly novel.

---

## 3. Prize landscape (from source)

| Prize | Payout | Problems | Acceptance rule | Checkability |
|-------|--------|----------|-----------------|--------------|
| Clay Millennium | $1M each | 6 open | Published + 2 years + community acceptance | Decade-scale |
| Erdős #10000 | $10,000 | 2 | Proof/counterexample | Too hard |
| Erdős #5000 | $5,000 | 1 | Proof/counterexample | Too hard |
| Erdős #1000 | $1,000 | 10 | Varies | Varies |
| Erdős #500 | $500 | 32 | Varies | Many checkable |
| Erdős #250 | $250 | 20 | Varies | Varies |

## 4. Commit

Verification notes + hardening fixes committed to `swarm/bounties/math/`.