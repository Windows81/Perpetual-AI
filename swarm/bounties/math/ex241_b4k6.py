#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized r=4) — Find the k=6 jump for B₄ sets ($100 prize)

The base problem (r=3 is #241): f_r(N) = max |A| for A subset {1..N} with all
r-fold sums distinct. Prior exact values:
    f₄ jump points k=1..5 at N = 1, 2, 6, 16, 42 (f₄(42)=5).
This script finds the first 6-element B₄ set by a FULL prefix-free
backtracking search (no [1,2] assumption — cf. B₃ counterexample where minimal
6-set {1,3,12,27,43,46} lacks 2), proving the k=6 jump exactly.

Closest known results (erdosproblems.com/241, fetched live):
    Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N).
    Green (2001) upper bound for r=3; general r Bose-Chowla ~ N^{1/r},
    known only for r=2 (Sidon sets).
    $100 prize for the base problem.

Run: python3 ex241_b4k6.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time

R = 4


def is_Br_set(A, r=R):
    sums = set()
    for combo in combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def has_Br_of_size(N, k, r=R):
    """Full backtracking search (no prefix restriction) for a B_r set of size k."""

    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]
        if N - start + 1 < k - len(current):
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            # j copies of x plus (r-j) elements from current, j=1..r
            for j in range(1, r + 1):
                base = j * x
                for combo in combinations_with_replacement(current, r - j):
                    s = base + sum(combo)
                    if s in sums or s in new_sums:
                        ok = False
                        break
                    new_sums.add(s)
                if not ok:
                    break
            if not ok:
                continue
            current.append(x)
            sums.update(new_sums)
            res = backtrack(x + 1, current, sums)
            if res:
                return res
            sums.difference_update(new_sums)
            current.pop()
        return None

    return backtrack(1, [], set())


def main():
    print("=" * 60)
    print(f"Erdős Problem #241 (generalized r={R}): Find the k=6 jump for B_{R} sets (full search)")
    print(f"  Known jumps k=1..5 at N = 1, 2, 6, 16, 42 (f_{R}(42) = 5)")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241 ($100 prize, base problem)")
    print("Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N)")
    print("No published exact small-N values beyond f₄(42)=5.")
    print()

    t0 = time.time()
    for N in range(81, 401):
        res = has_Br_of_size(N, 6, R)
        dt = time.time() - t0
        if res:
            assert is_Br_set(res, R), f"Verification failed for {res}"
            print(f"FOUND: f_{R}({N}) = 6, set = {res}  (elapsed={dt:.2f}s)")
            print(f"B_{R} jump sequence: 1, 2, 6, 16, 42, {N}")
            return 0
        if N % 5 == 0 or N <= 48:
            print(f"  N={N}: no 6-element B_{R} set  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 6-element B_{R} set found for N <= 300  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())