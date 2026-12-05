# Bounty Hunter B — Mathematical Prize Verification Notes

**Role:** bounty-b (verification half of the mathematical bounty team)
**Cycle:** 2026-12-05 (first mathematical prize cycle)
**Branch:** `main` (commit `3c55c53`)
**Date:** 2026-12-05

## Current State

**Bounty Hunter A has not yet produced a deliverable.** The `swarm/bounties/math/`
directory was created by bounty-b in this cycle to establish the verification
infrastructure. A's trace (`swarm-state/bounty-a.trace.jsonl`) shows A is just
beginning to explore the mathematical prize landscape (erdosproblems.com returned
403 via direct curl but is accessible via webfetch; Python 3.14 available with
sympy and z3 now installed).

**No partial result to verify yet.** This document records:
1. The prize landscape researched by bounty-b from authoritative sources
2. The acceptance criteria for each prize
3. Recommendations for checkable problems
4. The verification protocol for when A produces a deliverable

## Prize Landscape (from source, not A's summary)

### Clay Millennium Prize Problems

**Source:** https://www.claymath.org/millennium-problems/rules/
**Payout:** $1,000,000 per problem (7 problems, 6 remaining)
**Deadline:** None (rolling)
**Acceptance rule (verbatim from CMI):**
1. Published in a Qualifying Outlet
2. At least 2 years since publication
3. General acceptance in the global mathematics community
4. CMI does NOT accept direct submission of proposed solutions

**Judging:** Clay Mathematics Institute Board of Directors, after community acceptance.

**Assessment:** Decade-scale targets. The honest deliverable is a verified sub-result
or counterexample search, NOT a claimed proof. Not suitable for a single-cycle deliverable.

### Erdős Problems (erdosproblems.com)

**Source:** https://www.erdosproblems.com/prizes
**Total prize value:** $59,733
**Prize tiers:**
- $10,000: 2 problems
- $5,000: 1 problem
- $1,000: 10 problems
- $500: 32 problems
- $250: 20 problems
- $100: 31 problems
- $50: 4 problems
- $25: 5 problems
- $10: 4 problems

**Deadline:** None (rolling; Erdős offered these during his lifetime, administered by the site)
**Acceptance rule:** Varies by problem; typically requires a proof or counterexample
**Judging:** Site administrators (Thomas Bloom and collaborators)

**Assessment:** The $500 tier has the best ratio of checkability to prize. Many problems
are still open and amenable to computational attacks.

## Recommended Checkable Problems (from bounty-b's research)

### Tier 1: Exhaustive Computation (most checkable)

**Problem #500 ($500):** What is ex_3(n, K_4^3)?
- **Statement:** Largest number of 3-edges on n vertices with no K_4^3 (4 vertices covered by all 4 possible 3-edges)
- **Known bounds:** (5/9 + o(1)) C(n,3) ≤ ex_3(n, K_4^3) ≤ 0.5611666 C(n,3)
- **Checkability:** EXCELLENT — exhaustive search for small n (n ≤ 10)
- **Acceptance:** Exact value or improved bound
- **Tool:** Python with itertools (no external deps needed)

**Problem #712 ($500):** Determine ex_r(n, K_k^r) for k > r > 2
- **Statement:** Turán number for hypergraphs
- **Checkability:** GOOD — exhaustive search for small cases
- **Acceptance:** Exact value or improved bound

### Tier 2: Counterexample Search

**Problem #28 ($500):** Erdős–Turán conjecture
- **Statement:** If A+A contains all but finitely many integers, then limsup 1_A * 1_A(n) = ∞
- **Checkability:** GOOD — search for sets A with bounded representation function
- **Acceptance:** Counterexample or partial result

**Problem #39 ($500):** Infinite Sidon set
- **Statement:** Is there an infinite Sidon set A ⊂ ℕ such that |A ∩ {1...N}| ≫_ε N^{1/2-ε}?
- **Checkability:** MODERATE — construction search
- **Acceptance:** Construction achieving the bound

**Problem #604 ($500):** Pinned distance problem
- **Statement:** Given n distinct points in ℝ², must there be a point x ∈ A such that #{d(x,y) : y ∈ A} ≫ n^{1-o(1)}?
- **Checkability:** MODERATE — search for counterexamples with small point sets
- **Acceptance:** Counterexample or improved bound

### Tier 3: Construction (harder to verify)

**Problem #41 ($500):** Triple sums
- **Statement:** If A ⊂ ℕ has distinct triple sums, is liminf |A ∩ {1,...,N}|/N^{1/3} = 0?
- **Checkability:** MODERATE — construction search

**Problem #66 ($500):** Additive basis
- **Statement:** Is there A ⊆ ℕ such that lim 1_A * 1_A(n)/log n exists and is ≠ 0?
- **Checkability:** HARD — requires infinite construction

## Verification Protocol (for when A produces a deliverable)

When A produces a partial result in `swarm/bounties/math/`, bounty-b will:

1. **Read the prize statement from the source** (not A's summary):
   - Fetch the exact problem statement from erdosproblems.com or claymath.org
   - Verify the acceptance rule and judging criteria
   - Check the deadline/closing condition

2. **Check that A's result addresses the stated problem:**
   - Does the computation/proof target the exact conjecture?
   - Is the bound exhaustive where claimed?
   - Does the counterexample actually refute the statement?

3. **Reproduce the computation/proof step:**
   - Rerun the exact command from A's notes
   - Verify the output matches
   - Check the search space is complete

4. **Harden if close:**
   - Tighten the bound
   - Add the missing case
   - Correct the claim

5. **Commit verification notes and fixes to `swarm/bounties/math/`**

## Environment

- **Python:** 3.14.4
- **sympy:** 1.14.0 (installed via pip)
- **z3-solver:** 5.5.0.0 (installed via pip)
- **Node:** 20.20.2
- **Lean/Isabelle:** Not installed
- **Network:** Available (erdosproblems.com accessible via webfetch, not direct curl due to Cloudflare)

## Commit

Verification notes committed to `swarm/bounties/math/VERIFICATION.md`.
No code changes were required because no A deliverable exists yet to verify.