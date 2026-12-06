#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized r=4) — Find the k=6 jump for B₄ sets ($100 prize)

CONDITIONAL SEARCH: restricted to sets with prefix [1, 2].
The B₃ counterexample (minimal 6-set {1,3,12,27,43,46} lacks 2) proves
this prefix assumption is NOT WLOG. Any f₄(N)=6 found here is a LOWER
BOUND; true f₄(N) could be 6 at smaller N with a set not containing 2.

Optimized with precomputed subset-sum tables (mset[m] = sums of exactly m
elements with replacement).
"""

from __future__ import annotations
import sys
import time

R = 4


def mset_build(current, r=R):
    """mset[m] = set of sums of exactly m elements (with replacement) from current."""
    mset = [set() for _ in range(r + 1)]
    mset[0].add(0)
    for x in current:
        for m in range(1, r + 1):
            for s in mset[m - 1]:
                mset[m].add(x + s)
    return mset


def mset_add(mset, x, r=R):
    """Return new mset after adding x (does not mutate input)."""
    new = [set(s) for s in mset]
    for m in range(1, r + 1):
        for s in new[m - 1]:
            new[m].add(x + s)
    return new


def has_Br_of_size_fixed(N, k, fixed_prefix, r=R):
    """Backtracking search with fixed prefix for a B_r set of size k."""
    current = list(fixed_prefix)
    mset = mset_build(current, r)
    sums = mset[r]
    start = fixed_prefix[-1] + 1 if fixed_prefix else 1

    def backtrack(start, current, mset, sums, remaining):
        if remaining == 0:
            return current[:]
        if N - start + 1 < remaining:
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            for j in range(1, r + 1):
                base = j * x
                for s in mset[r - j]:
                    v = base + s
                    if v in sums or v in new_sums:
                        ok = False
                        break
                    new_sums.add(v)
                if not ok:
                    break
            if not ok:
                continue
            current.append(x)
            new_mset = mset_add(mset, x, r)
            res = backtrack(x + 1, current, new_mset, sums | new_sums, remaining - 1)
            if res:
                return res
            current.pop()
        return None

    return backtrack(start, current, mset, sums, k - len(fixed_prefix))


def is_Br_set(A, r=R):
    sums = set()
    from itertools import combinations_with_replacement
    for combo in combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print(f"Erdős Problem #241 (generalized r={R}): Find the k=6 jump for B_{R} sets [PREFIX-CONDITIONAL]")
    print(f"  Known jumps k=1..5 at N = 1, 2, 6, 16, 42 (f_{R}(42) = 5)")
    print("  Prior full-search: no 6-element B₄ set for N=43..85")
    print("  This search: prefix [1,2] — result is a LOWER BOUND")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241 ($100 prize, base problem)")
    print("Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N)")
    print()

    t0 = time.time()
    for N in range(102, 601):
        res = has_Br_of_size_fixed(N, 6, [1, 2], R)
        dt = time.time() - t0
        if res:
            assert is_Br_set(res, R), f"Verification failed for {res}"
            print(f"FOUND: f_{R}({N}) >= 6, set = {res}  (elapsed={dt:.2f}s)")
            print(f"B_{R} jump sequence (prefix [1,2]): 1, 2, 6, 16, 42, {N}")
            return 0
        if N % 25 == 0 or N <= 90:
            print(f"  N={N}: no 6-element B_{R} set with prefix [1,2]  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 6-element B_{R} set with prefix [1,2] found for N <= 600  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())