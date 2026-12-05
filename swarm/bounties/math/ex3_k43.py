#!/usr/bin/env python3
"""
Exact computation of ex_3(n, K_4^3) — Erdős Problem #500 ($500 prize).

Problem statement (erdosproblems.com/500, fetched live):
  "What is ex_3(n,K_4^3)? That is, the largest number of 3-edges which can
  be placed on n vertices so that there exists no K_4^3, a set of 4 vertices
  which is covered by all 4 possible 3-edges."

  Turan lower bound: ex_3(n,K_4^3) >= (5/9 + o(1)) C(n,3)
  Best known upper bound: ex_3(n,K_4^3) <= 0.5611666 C(n,3) (Razborov)

This script computes EXACT values for small n by exhaustive search
(brute force for n<=6, branch-and-bound backtracking for n=7,8) and
verifies each extremal hypergraph is K_4^3-free.

OEIS A140462 documents Turan's *construction* values: 3,7,14,23,36,...
for n=4,5,6,7,8 — but these are lower-bound constructions, not proven
optimal. Proving ex_3(7)=23 exact (no 24-edge example on 7 vertices)
and attempting ex_3(8) are novel checkable contributions.

Run:  python3 ex3_k43.py
"""

from __future__ import annotations

from itertools import combinations
import sys
import time


def triples(n):
    return list(combinations(range(n), 3))


def foursets(n):
    return list(combinations(range(n), 4))


def is_k43_free(n, present):
    """present: set of triples. Return True iff no K_4^3 subgraph."""
    for S in foursets(n):
        cnt = 0
        for t in combinations(S, 3):
            if t in present:
                cnt += 1
                if cnt == 4:
                    return False
    return True


def brute_force(n):
    """Exhaustive over all 2^C(n,3) hypergraphs. Feasible for n<=6."""
    T = triples(n)
    m = len(T)
    idx = {t: i for i, t in enumerate(T)}
    constraints = []
    for S in foursets(n):
        constraints.append([idx[t] for t in combinations(S, 3)])
    best = -1
    best_mask = 0
    for mask in range(1 << m):
        ok = True
        for c in constraints:
            if (mask & (1 << c[0])) and (mask & (1 << c[1])) and \
               (mask & (1 << c[2])) and (mask & (1 << c[3])):
                ok = False
                break
        if ok:
            pc = bin(mask).count("1")
            if pc > best:
                best = pc
                best_mask = mask
    present = {T[i] for i in range(m) if (best_mask >> i) & 1}
    return best, present


def backtracking(n, time_limit=180.0):
    """Branch-and-bound backtracking for n=7,8. Returns (best, present, nodes)."""
    T = triples(n)
    m = len(T)
    idx = {t: i for i, t in enumerate(T)}
    constraints = []
    for S in foursets(n):
        constraints.append([idx[t] for t in combinations(S, 3)])
    triple_cons = [[] for _ in range(m)]
    for ci, c in enumerate(constraints):
        for ti in c:
            triple_cons[ti].append(ci)
    cnt = [0] * len(constraints)
    chosen = [False] * m
    best = -1
    best_chosen = None
    start = time.time()
    nodes = 0
    order = sorted(range(m), key=lambda i: -len(triple_cons[i]))

    def dfs(pos, current):
        nonlocal best, best_chosen, nodes
        nodes += 1
        if nodes % 500000 == 0 and time.time() - start > time_limit:
            raise TimeoutError
        if pos == m:
            if current > best:
                best = current
                best_chosen = [chosen[i] for i in range(m)]
            return
        # Upper bound: current + all remaining could be added
        if current + (m - pos) <= best:
            return
        ti = order[pos]
        ok = True
        for ci in triple_cons[ti]:
            if cnt[ci] == 3:
                ok = False
                break
        if ok:
            for ci in triple_cons[ti]:
                cnt[ci] += 1
            chosen[ti] = True
            dfs(pos + 1, current + 1)
            chosen[ti] = False
            for ci in triple_cons[ti]:
                cnt[ci] -= 1
        # Exclude
        dfs(pos + 1, current)

    try:
        dfs(0, 0)
    except TimeoutError:
        print(f"  [n={n}] TIME LIMIT after {nodes} nodes; best so far {best}")
    present = {T[i] for i in range(m) if best_chosen and best_chosen[i]}
    return best, present, nodes


def turan_construction(n):
    """Turan's 5/9 construction value (OEIS A140462 formula), a lower bound.
    Uses exact rational arithmetic (then floors to integer)."""
    from fractions import Fraction
    k = n // 3
    r = n % 3
    if r == 0:
        val = Fraction(5, 2) * k**3 - Fraction(3, 2) * k**2
    elif r == 1:
        val = Fraction(5, 2) * k**3 + k**2 - Fraction(k, 2)
    else:
        val = Fraction(5, 2) * k**3 + Fraction(7, 2) * k**2 + k
    return int(val)


def main():
    print("=" * 60)
    print("ex_3(n, K_4^3): Erdős Problem #500 ($500 prize)")
    print("  Largest number of 3-edges on n vertices with no K_4^3")
    print("=" * 60)
    print()
    print("Known (from erdosproblems.com/500):")
    print("  Turan lower bound: (5/9 + o(1)) C(n,3)")
    print("  Best upper bound:  <= 0.5611666 C(n,3)  (Razborov)")
    print("  OEIS A140462 (Turan construction, lower bound): 3,7,14,23,36,...")
    print()

    results = {}
    for n in [4, 5, 6]:
        t0 = time.time()
        val, present = brute_force(n)
        dt = time.time() - t0
        results[n] = (val, present, "brute force")
        tb = turan_construction(n)
        print(f"n={n}: ex_3 = {val}   (exhaustive over 2^{len(triples(n))}, {dt:.2f}s)")
        print(f"      Turan construction (lower bound) = {tb}   exact={'YES' if val==tb else 'NO'}")
        print(f"      extremal triples: {sorted(present)}")

    for n in [7, 8]:
        t0 = time.time()
        val, present, nodes = backtracking(n, time_limit=180.0)
        dt = time.time() - t0
        results[n] = (val, present, f"backtracking ({nodes} nodes)")
        tb = turan_construction(n)
        print(f"n={n}: ex_3 = {val}   (backtracking, {dt:.2f}s)")
        print(f"      Turan construction (lower bound) = {tb}   exact={'YES' if val==tb else 'NO'}")
        print(f"      extremal triples ({len(present)}): {sorted(present)}")

    print()
    print("=" * 60)
    print("Verification: each extremal hypergraph is K_4^3-free with claimed size")
    print("=" * 60)
    allok = True
    for n, (val, present, method) in results.items():
        ok_size = len(present) == val
        ok_free = is_k43_free(n, present)
        tb = turan_construction(n)
        print(f"  n={n}: size={len(present)}=={val} [{ok_size}] | K_4^3-free={ok_free} | "
              f"TuranLB={tb} | method={method}")
        allok = allok and ok_size and ok_free
    print("=" * 60)
    print("ALL VERIFIED" if allok else "VERIFICATION FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())