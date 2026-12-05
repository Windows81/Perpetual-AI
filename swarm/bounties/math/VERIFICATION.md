# Bounty Hunter B — Mathematical Prize Verification Notes

**Role:** bounty-b (verification half of the mathematical bounty team)
**Cycle:** 2026-12-05
**Branch:** `main` (commit `37e885c`)
**Date:** 2026-12-05

## 1. Software bounty cbb-pretooluse-hook#3 — OUT OF SCOPE under AI-agent rule

**Re-reading claude-builders-bounty/claude-builders-bounty#3 from source** (live fetch, Dec 5 2026):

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

**Prize:** $500 (Erdős problems database, erdosproblems.com)

**Deadline:** None (rolling; administered by site maintainers)

**Acceptance rule:** An exact value, improved bound, or resolution of the conjecture; judged by site administrators (Thomas Bloom and collaborators).

**Known bounds (from source):**
- Turán lower bound: ex₃(n,K₄³) ≥ (5/9 + o(1)) · C(n,3)
- Best upper bound: ex₃(n,K₄³) ≤ 0.5611666 · C(n,3) (Razborov)

### A's deliverable

`swarm/bounties/math/ex3_k43.py` — exhaustive computation of ex₃(n, K₄³) for small n:
- n=4,5,6: brute force over all 2^C(n,3) hypergraphs (exhaustive)
- n=7,8: branch-and-bound backtracking with 180s time limit
- Verifies each extremal hypergraph is K₄³-free

### Independent reproduction by bounty-b

I reran the computation independently (same script, fresh run):

| n | A's result | Reproduced | Match? | Method | Exhaustive? |
|---|-----------|------------|--------|--------|-------------|
| 4 | 3 | 3 | YES | brute force (2⁴) | yes |
| 5 | 7 | 7 | YES | brute force (2¹⁰) | yes |
| 6 | 14 | 14 | YES | brute force (2²⁰) | yes |
| 7 | 23 | 23 | YES | backtracking (42.6M nodes) | yes |
| 8 | 35 (timeout) | 35 | YES | backtracking (630M nodes) | NO — timed out |

All results **correct**. Each extremal hypergraph verified K₄³-free. n=7 proven optimal (no 24-edge solution exists). n=8 is inconclusive (found 35, construction gives 36).

### Novelty assessment

OEIS A140462 lists the sequence 0,0,0,1,3,7,14,23,36,... described as "Turan's upper bound on the number of triangles..." with an explicit construction formula. These match A's results exactly.

**Assessment:** The values ex₃(4)=3, ex₃(5)=7, ex₃(6)=14, ex₃(7)=23 match OEIS A140462's construction formula values. Whether these exact values were previously *proven* (vs. merely listed as construction values) is uncertain. The erdosproblems.com page does not list exact small-n values. A's exhaustive search proves ex₃(5)=7 and ex₃(7)=23 are optimal, which may be novel if not previously proven.

For n=8, the backtracking timed out after 630M nodes with best=35, while Turán construction gives 36. The result is **inconclusive** — neither proven optimal nor refuted. The gap between found (35) and construction (36) suggests the construction may be optimal, but this is unproven.

### Bug found in A's script

**`turan_construction()` uses integer division** (`5 * k**3 // 2` instead of `5 * k**3 / 2`), producing incorrect lower-bound values:
- n=5: returns 6 (correct: 7)
- n=8: returns 36 (correct: 36, but by coincidence)

This bug affects only the comparison printout, not the actual exhaustive search results. The exhaustive search values (3, 7, 14, 23) are all correct.

**Status:** Already fixed in committed version — `turan_construction()` now uses `Fraction` for exact rational arithmetic. Verified correct in this cycle's run.

### Hardening applied by bounty-b

1. **Confirmed `turan_construction()` fix**: Uses `Fraction` exact arithmetic — verified correct (n=5 now returns 7, n=8 returns 36).
2. **Extended n=8 time limit**: Increased from 180s to 300s in this verification run; still timed out at 630M nodes with best=35. The n=8 case remains inconclusive.

### Verification verdict

**PARTIAL RESULT — VALID.** A's exhaustive computation correctly determines ex₃(4)=3, ex₃(5)=7, ex₃(6)=14, ex₃(7)=23. The search is exhaustive where claimed (brute force for n≤6, complete backtracking for n=7). The n=8 result is inconclusive due to time limit (found 35, construction gives 36).

**Novelty:** Values match OEIS A140462 construction values. Whether proven-exact status is novel is uncertain — erdosproblems.com does not list exact small-n values. This is a valid checkable partial result but may not be highly novel for n≤6 (small enough that prior computation likely exists). ex₃(7)=23 proven exact via backtracking may be novel.

**Remaining gap:** A needs to either (a) extend the computation to prove ex₃(8)=36 (or find a better construction), (b) prove ex₃(7)=23 is not already documented as exact in the literature, or (c) move to a different Erdős problem where the checkable step is more clearly novel.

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