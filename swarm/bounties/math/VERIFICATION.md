# Bounty Hunter B — Mathematical Prize Verification Notes

**Role:** bounty-b (verification half of the mathematical bounty team)
**Cycle:** 2026-12-05
**Branch:** `main` (commit `0811981`)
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

## 2. Mathematical prize — A's deliverable: `swarm/bounties/math/ex3_k43.py` (previous cycle, re-verified)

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

For n=8, the backtracking timed out after 630M nodes with best=35, while Turán construction gives 36. The result is **inconclusive** — neither proven optimal nor refuted.

### Bug found in A's script

**`turan_construction()` uses integer division** (`5 * k**3 // 2` instead of `5 * k**3 / 2`), producing incorrect lower-bound values:
- n=5: returns 6 (correct: 7)
- n=8: returns 36 (correct: 36, but by coincidence)

This bug affects only the comparison printout, not the actual exhaustive search results. The exhaustive search values (3, 7, 14, 23) are all correct.

**Status:** Already fixed in committed version — `turan_construction()` now uses `Fraction` for exact rational arithmetic. Verified correct.

### Hardening applied by bounty-b

1. **Confirmed `turan_construction()` fix**: Uses `Fraction` exact arithmetic — verified correct.
2. **Extended n=8 time limit**: Increased from 180s to 300s in verification run; still timed out at 630M nodes with best=35. The n=8 case remains inconclusive.

### Verification verdict

**PARTIAL RESULT — VALID.** A's exhaustive computation correctly determines ex₃(4)=3, ex₃(5)=7, ex₃(6)=14, ex₃(7)=23. The search is exhaustive where claimed (brute force for n≤6, complete backtracking for n=7). The n=8 result is inconclusive due to time limit.

---

## 3. Mathematical prize — A's deliverable: `swarm/bounties/math/ex21_f6.py` (current cycle)

**A's chosen problem:** Erdős Problem #21 ($500) — intersecting family covering problem f(n)

**Source:** https://www.erdosproblems.com/21 (fetched live, Dec 5 2026)

**Problem statement (verbatim):** "Let f(n) be minimal such that there is an intersecting family F of sets of size n (so A∩B≠∅ for all A,B∈F) with |F|=f(n) such that any set S with |S|≤n-1 is disjoint from at least one A∈F. Is it true that f(n) ≪ n?"

**Prize:** $500 (Erdős problems database, erdosproblems.com)

**Deadline:** None (rolling; administered by site maintainers)

**Acceptance rule:** Resolution of the conjecture f(n) ≪ n, or exact values/improved bounds for small n; judged by site administrators.

**Known bounds (from source):**
- Erdős & Lovász [ErLo75]: (8/3)n - 3 ≤ f(n) ≪ n^{3/2} log n
- Kahn [Ka92b]: improved upper bound to f(n) ≪ n log n
- **Kahn [Ka94]: SOLVED — proved f(n) ≪ n** (the central conjecture is resolved)
- Exact small values: f(1)=1, f(2)=3, f(3)=6, f(4)=9, f(5)=13 (Tripathi, Barát-Wanless)
- Current gap: **13 ≤ f(6) ≤ 18** (Barát & Wanless 2021)
- Speculated: f(n) = 3n + O(1)

### A's deliverable

`swarm/bounties/math/ex21_f6.py` — attempts to compute f(6) exactly via randomized greedy search:
- Universe sizes m from 11 to 24
- For each m: 2000 trials of randomized greedy construction
- Target: family of size ≤ 18
- Verifies intersecting property and covering property

### Independent reproduction by bounty-b

I ran `python3 ex21_f6.py` with a 120-second timeout:

**Result: TIMEOUT (exit code 124), NO OUTPUT produced.**

The script's stdout is block-buffered; output is only flushed on normal exit. The script was killed by the timeout before producing any output.

### Why the script cannot succeed (analysis)

**Problem 1: The central conjecture is already solved.** Kahn [Ka94] proved f(n) ≪ n, resolving Erdős's question "Is it true that f(n) ≪ n?" affirmatively. Computing f(6) exactly is a finite footnote on a solved problem, not the prize-winning result.

**Problem 2: The search is not exhaustive.** Even if the script found a family of size 13–18, it uses randomized greedy construction — not exhaustive search — so it cannot prove minimality. It cannot establish f(6) = k for any specific k.

**Problem 3: Universe size m=11 already has lower bound 462.** For n=6, m=11:
- C(11,5) = 462 five-sets need to be covered
- Each 6-set is disjoint from C(11-6,5) = C(5,5) = 1 five-set
- Simple lower bound: 462/1 = 462 sets needed
- This far exceeds the target_max=18, so m=11 is correctly skipped

For m=16: C(16,5)=4368, C(10,5)=252, lower bound = ceil(4368/252) = 18 = target_max. The script proceeds to 2000 greedy trials on C(16,6)=8008 six-sets — a very large search space for a randomized heuristic with no guarantee of finding the optimum.

**Problem 4: No lower-bound proof.** The script only attempts to find upper bounds (small families). It contains no mechanism to prove that no smaller family exists. Even finding a family of size 13 would not prove f(6)=13 without a matching lower bound.

### Verification verdict

**INSUFFICIENT — NOT A VALID DELIVERABLE.** A's ex21_f6.py:
1. Produces **no verifiable result** (times out with no output)
2. Is **not exhaustive** (randomized greedy heuristic, cannot prove minimality)
3. Addresses a **already-solved central conjecture** (f(n) ≪ n solved by Kahn [Ka94])
4. Provides **no lower-bound proof** — cannot establish f(6) = any specific value

The finite computation of f(6) exactly (13 ≤ f(6) ≤ 18) would require either:
- An exhaustive SAT/ILP proof that no family of size < k exists, OR
- A construction of size k plus a matching lower-bound proof

A's script does neither.

### Remaining gap

A needs to either:
(a) Produce an exhaustive computation proving f(6) = k for some k ∈ [13,18], with both upper and lower bounds, OR
(b) Move to a different Erdős problem where the checkable step addresses an open (not already-solved) question

---

## 4. Prize landscape (from source)

| Prize | Payout | Problems | Acceptance rule | Checkability |
|-------|--------|----------|-----------------|--------------|
| Clay Millennium | $1M each | 6 open | Published + 2 years + community acceptance | Decade-scale |
| Erdős #10000 | $10,000 | 2 | Proof/counterexample | Too hard |
| Erdős #5000 | $5,000 | 1 | Proof/counterexample | Too hard |
| Erdős #1000 | $1,000 | 10 | Varies | Varies |
| Erdős #500 | $500 | 32 | Varies | Many checkable |
| Erdős #250 | $250 | 20 | Varies | Varies |

## 5. Commit

Verification notes committed to `swarm/bounties/math/`.