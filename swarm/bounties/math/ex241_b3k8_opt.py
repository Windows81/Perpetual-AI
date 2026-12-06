#!/usr/bin/env python3
"""
Erdős Problem #241 — Find the k=8 jump for B_3 sets ($100 prize) [OPTIMIZED]

The base problem: f(N) = max |A| for A subset {1..N} with all a+b+c distinct.
Prior exact values (ex241_b3set.py, ex241_b3k6.py, ex241_b3k7.py):
    jump points k=1..7 at N = 1, 2, 5, 12, 24, 46, 83.
This script finds the first 8-element B_3 set by a FULL prefix-free
backtracking search using precomputed subset-sum tables (mset[m] = sums of
exactly m elements with replacement).

Closest known results (erdosproblems.com/241, fetched live):
    Bose-Chowla (1962): (1+o(1)) N^{1/3} <= f(N).
    Green (2001): f(N) <= ((7/2)^{1/3}+o(1)) N^{1/3} ~ 1.519 N^{1/3}.
    No published exact small-N values beyond N=83.

Run: python3 ex241_b3k8_opt.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def mset_build(current, r=3):
    """mset[m] = set of sums of exactly m elements (with replacement) from current."""
    mset = [set() for _ in range(r + 1)]
    mset[0].add(0)
    for x in current:
        for m in range(1, r + 1):
            for s in mset[m - 1]:
                mset[m].add(x + s)
    return mset


def mset_add(mset, x, r=3):
    """Return new mset after adding x (does not mutate input)."""
    new = [set(s) for s in mset]
    for m in range(1, r + 1):
        for s in new[m - 1]:
            new[m].add(x + s)
    return new


def has_B3_of_size(N, k, fixed_prefix=None, r=3):
    """Full backtracking search (no prefix restriction unless fixed_prefix given)."""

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


def is_B3_set(A):
    sums = set()
    for a, b, c in combinations_with_replacement(A, 3):
        s = a + b + c
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print("Erdős Problem #241: Find the k=8 jump for B_3 sets (OPTIMIZED)")
    print("  Known jumps k=1..7 at N = 1, 2, 5, 12, 24, 46, 83")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241 ($100 prize)")
    print("Bose-Chowla (1962): (1+o(1))N^{1/3} <= f(N)")
    print("Green (2001): f(N) <= ((7/2)^{1/3}+o(1))N^{1/3} ~ 1.519 N^{1/3}")
    print()

    t0 = time.time()
    for N in range(84, 401):
        res = has_B3_of_size(N, 8, None, 3)
        dt = time.time() - t0
        if res:
            assert is_B3_set(res), f"Verification failed for {res}"
            print(f"FOUND: f({N}) = 8, set = {res}  (elapsed={dt:.2f}s)")
            print(f"B_3 jump sequence: 1, 2, 5, 12, 24, 46, 83, {N}")
            return 0
        if N % 5 == 0 or N <= 90:
            print(f"  N={N}: no 8-element B_3 set  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 8-element B_3 set found for N <= 400  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())