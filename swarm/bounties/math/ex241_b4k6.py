#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized r=4) — Find the k=6 jump for B₄ sets ($100 prize)

The base problem (r=3 is #241): f_r(N) = max |A| for A subset {1..N} with all
r-fold sums distinct. Prior exact values:
    f₄ jump points k=1..5 at N = 1, 2, 6, 16, 42 (f₄(42)=5).
This script finds the first 6-element B₄ set by a FULL prefix-free
backtracking search (no [1,2] assumption — cf. B₃ counterexample where minimal
6-set {1,3,12,27,43,46} lacks 2), proving the k=6 jump exactly.
Optimized with precomputed subset-sum tables (mset[m] = sums of exactly m
elements with replacement), as used successfully for B₈/B₉.

Closest known results (erdosproblems.com/241, fetched live):
    Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N).
    Green (2001) upper bound for r=3; general r Bose-Chowla ~ N^{1/r},
    known only for r=2 (Sidon sets).
    $100 prize for the base problem.

Run: python3 ex241_b4k6.py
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


def has_Br_of_size(N, k, fixed_prefix=None, r=R):
    """Full backtracking search (no prefix restriction unless fixed_prefix given)
    for a B_r set of size k. Uses precomputed subset-sum tables."""

    current = list(fixed_prefix) if fixed_prefix else []
    mset = mset_build(current, r)
    sums = mset[r]
    start = (fixed_prefix[-1] + 1) if fixed_prefix else 1

    def backtrack(start, current, mset, sums, remaining):
        if remaining == 0:
            return current[:]
        if N - start + 1 < remaining:
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            # j copies of x plus (r-j) elements from current, j=1..r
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

    return backtrack(start, current, mset, sums, k - len(current))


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
    print(f"Erdős Problem #241 (generalized r={R}): Find the k=6 jump for B_{R} sets (optimized)")
    print(f"  Known jumps k=1..5 at N = 1, 2, 6, 16, 42 (f_{R}(42) = 5)")
    print("  Prior: no 6-element B₄ set for N=43..85 (full prefix-free search)")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241 ($100 prize, base problem)")
    print("Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N)")
    print("No published exact small-N values beyond f₄(42)=5.")
    print()

    t0 = time.time()
    for N in range(86, 801):
        res = has_Br_of_size(N, 6, None, R)
        dt = time.time() - t0
        if res:
            assert is_Br_set(res, R), f"Verification failed for {res}"
            print(f"FOUND: f_{R}({N}) = 6, set = {res}  (elapsed={dt:.2f}s)")
            print(f"B_{R} jump sequence: 1, 2, 6, 16, 42, {N}")
            return 0
        if N % 25 == 0 or N <= 90:
            print(f"  N={N}: no 6-element B_{R} set  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 6-element B_{R} set found for N <= 800  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())