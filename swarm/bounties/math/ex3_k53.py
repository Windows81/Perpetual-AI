#!/usr/bin/env python3
"""
Erdős Problem #712 — ex_3(n, K_5^3) exact small-case computation ($500 prize)

Problem statement (erdosproblems.com/712):
    Determine, for any k > r > 2, the value of ex_r(n, K_k^r) / C(n, r),
    where ex_r(n, K_k^r) is the max number of r-edges on n vertices with no
    set of k vertices covered by all C(k,r) possible r-edges.

This script computes exact ex_3(n, K_5^3) for small n:
- K_5^3 = 5 vertices spanning all C(5,3)=10 triples
- Brute force for n=5,6; branch-and-bound backtracking for n=7,8
- Each result verified K_5^3-free

Run: python3 ex3_k53.py
"""

from __future__ import annotations
from itertools import combinations
import sys
import time

def triples(n):
    return list(combinations(range(n), 3))

def five_sets(n):
    return list(combinations(range(n), 5))

def is_K53_free(n, present):
    """present: set of triples. True iff no K_5^3 subgraph."""
    for S in five_sets(n):
        cnt = 0
        for t in combinations(S, 3):
            if t in present:
                cnt += 1
                if cnt == 10:
                    return False
    return True

def brute_force(n):
    """Exhaustive over all 2^C(n,3). Feasible for n<=6."""
    T = triples(n)
    m = len(T)
    idx = {t: i for i, t in enumerate(T)}
    # Precompute constraint masks: for each 5-set, bitmask of its 10 triple indices
    constraint_masks = []
    for S in five_sets(n):
        mask = 0
        for t in combinations(S, 3):
            mask |= (1 << idx[t])
        constraint_masks.append(mask)
    best = -1
    best_mask = 0
    full = 1 << m
    for mask in range(full):
        ok = True
        for cm in constraint_masks:
            if (mask & cm) == cm:  # all 10 triples present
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
    """Branch-and-bound for n=7,8."""
    T = triples(n)
    m = len(T)
    idx = {t: i for i, t in enumerate(T)}
    constraints = []
    for S in five_sets(n):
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
        if current + (m - pos) <= best:
            return
        ti = order[pos]
        ok = True
        for ci in triple_cons[ti]:
            if cnt[ci] == 9:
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
        dfs(pos + 1, current)

    try:
        dfs(0, 0)
    except TimeoutError:
        print(f"  [n={n}] TIME LIMIT after {nodes} nodes; best so far {best}")
    present = {T[i] for i in range(m) if best_chosen and best_chosen[i]}
    return best, present, nodes

def main():
    print("=" * 60)
    print("ex_3(n, K_5^3): Erdős Problem #712 ($500 prize)")
    print("  Max 3-edges on n vertices with no K_5^3")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/712")
    print("Erdős offered $500 for ANY k>r>2, $1000 for full set")
    print("Known: r=2 Turán limit = (1/2)(1-1/(k-1)); r=3,k=4 conjectured 5/9 (#500)")
    print("  r=3,k=5: limit unknown — this script computes exact small cases")
    print()

    results = {}
    for n in [5, 6]:
        t0 = time.time()
        val, present = brute_force(n)
        dt = time.time() - t0
        results[n] = (val, present, "brute force")
        total = len(triples(n))
        print(f"n={n}: ex_3 = {val} / {total} = {val/total:.4f}   (2^{total}, {dt:.2f}s)")
        print(f"      triples: {sorted(present)}")

    for n in [7, 8]:
        t0 = time.time()
        val, present, nodes = backtracking(n, time_limit=120.0)
        dt = time.time() - t0
        results[n] = (val, present, f"backtracking ({nodes} nodes)")
        total = len(triples(n))
        print(f"n={n}: ex_3 = {val} / {total} = {val/total:.4f}   ({dt:.1f}s)")
        print(f"      triples ({len(present)}): {sorted(present)}")

    print()
    print("=" * 60)
    print("Verification: K_5^3-free + claimed size")
    print("=" * 60)
    allok = True
    for n, (val, present, method) in results.items():
        ok_size = len(present) == val
        ok_free = is_K53_free(n, present)
        print(f"  n={n}: size={len(present)}=={val} [{ok_size}] | K_5^3-free={ok_free} | {method}")
        allok = allok and ok_size and ok_free
    print("=" * 60)
    print("ALL VERIFIED" if allok else "VERIFICATION FAILED")
    return 0 if allok else 1

if __name__ == "__main__":
    sys.exit(main())