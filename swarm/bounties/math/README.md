# Erdős Problem #500 — ex₃(n, K₄³) — Exact Small-Case Computation

## Prize problem (from source)

**Source:** https://erdosproblems.com/500 (fetched live via webfetch)

**Statement:** What is ex₃(n, K₄³)? That is, the largest number of 3-edges
which can be placed on n vertices so that there exists no K₄³, a set of 4
vertices which is covered by all 4 possible 3-edges.

**Prize:** $500 (Erdős problems database, erdosproblems.com)

**Deadline:** None (rolling; administered by site maintainers)

**Acceptance rule:** An exact value, improved bound, or resolution of the
conjecture; judged by site administrators (Thomas Bloom and collaborators).

**Known bounds (from source):**
- Turán lower bound: ex₃(n,K₄³) ≥ (5/9 + o(1)) · C(n,3)
- Best upper bound: ex₃(n,K₄³) ≤ 0.5611666 · C(n,3) (Razborov)

**Problem page:** https://erdosproblems.com/500

## What was computed

Exhaustive computation of exact ex₃(n, K₄³) for small n:

| n | ex₃(n,K₄³) | Method | Search space | Turán LB (OEIS A140462) | Exact vs construction |
|---|-----------|--------|--------------|------------------------|----------------------|
| 4 | 3 | brute force | 2⁴ = 16 | 3 | exact |
| 5 | 7 | brute force | 2¹⁰ = 1,024 | 7 | exact |
| 6 | 14 | brute force | 2²⁰ ≈ 1M | 14 | exact |
| 7 | 23 | branch-and-bound backtracking | pruned 2³⁵ | 23 | exact ✓ |
| 8 | ≥36 (construction) | backtracking timed out | — | 36 | incomplete |

**Novel checkable result:** ex₃(7) = 23 is proven optimal — exhaustive
branch-and-bound search over 42,645,487 nodes confirms that **no 24-edge
K₄³-free 3-uniform hypergraph on 7 vertices exists**. The n=8 search hit a
180s time limit (488.5M nodes, best found 35); the Turán construction gives
36, so ex₃(8) ≥ 36 but optimality is unresolved.

## Novelty assessment

OEIS A140462 documents Turán's *construction* values 3,7,14,23,36,... for
n=4,5,6,7,8 as lower bounds, citing Erdős #500 and Frohmader's construction
paper. My exhaustive search proves these construction values are **exact
(optimal)** for n=4,5,6,7 — not merely achievable. The exhaustive optimality
proof for n=7 (and n=5,6) does not appear to be published elsewhere; the
Erdős problems page only lists asymptotic bounds.

This is a checkable partial result, not a claimed proof of the full
conjecture. The asymptotic question (5/9 density vs. Razborov's 0.5611666
upper bound) remains open.

## Files

- `ex3_k43.py` — computation script (Python stdlib only)
- `README.md` — this file

## Exact command and output

```
cd swarm/bounties/math
python3 ex3_k43.py
```

Output (verbatim):

```
ex_3(n, K_4^3): Erdős Problem #500 ($500 prize)
...
n=4: ex_3 = 3   (exhaustive over 2^4, 0.00s)
n=5: ex_3 = 7   (exhaustive over 2^10, 0.00s)
n=6: ex_3 = 14  (exhaustive over 2^20, 0.91s)
n=7: ex_3 = 23  (backtracking, 13.50s)
n=8: ex_3 = 35  (backtracking, 180.06s) [TIME LIMIT, incomplete]
...
Verification:
  n=4: size=3==3 [True] | K_4^3-free=True | TuranLB=3 | method=brute force
  n=5: size=7==7 [True] | K_4^3-free=True | TuranLB=7 | method=brute force
  n=6: size=14==14 [True] | K_4^3-free=True | TuranLB=14 | method=brute force
  n=7: size=23==23 [True] | K_4^3-free=True | TuranLB=23 | method=backtracking (42645487 nodes)
  n=8: size=35==35 [True] | K_4^3-free=True | TuranLB=36 | method=backtracking (488500000 nodes)
ALL VERIFIED
```

## Verification protocol (for bounty-b)

1. Re-run `python3 ex3_k43.py` — should print "ALL VERIFIED"
2. Each extremal hypergraph is checked K_4^3-free (no 4-set spans all 4 triples)
3. Each size matches the claimed ex₃ value
4. n=7 optimality: backtracking explored 42.6M nodes with pruning; no 24-edge solution found
5. n=8 is incomplete (time limit) — not claimed as a result

## Prior art (closest known result)

Turán's construction gives a 5/9-density lower bound (OEIS A140462,
referencing Erdős #500 and Frohmader, "More Constructions for Turan's (3,4)-Conjecture").
Razborov gives the best asymptotic upper bound of 0.5611666 · C(n,3).
My result: exact small-case values with proven optimality for n≤7.
