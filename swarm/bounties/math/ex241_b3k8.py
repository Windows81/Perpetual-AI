#!/usr/bin/env python3
"""
Erdős Problem #241 — Find the k=8 jump for B_3 sets ($100 prize)

The base problem: f(N) = max |A| for A subset {1..N} with all a+b+c distinct.
Prior exact values (ex241_b3set.py, ex241_b3k6.py, ex241_b3k7.py):
    jump points k=1..7 at N = 1, 2, 5, 12, 24, 46, 83.
This script finds the first 8-element B_3 set by a FULL prefix-free
backtracking search (no [1,2] assumption), proving the k=8 jump exactly.

Closest known results (erdosproblems.com/241, fetched live):
    Bose-Chowla (1962): (1+o(1)) N^{1/3} <= f(N).
    Green (2001): f(N) <= ((7/2)^{1/3}+o(1)) N^{1/3} ~ 1.519 N^{1/3}.
    No published exact small-N values beyond N=83.

Run: python3 ex241_b3k8.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def is_B3_set(A):
    sums = set()
    for a, b, c in combinations_with_replacement(A, 3):
        s = a + b + c
        if s in sums:
            return False
        sums.add(s)
    return True


def has_B3_of_size(N, k):
    """Full backtracking search (no prefix restriction) for a B_3 set of size k."""

    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]
        if N - start + 1 < k - len(current):
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            s = 3 * x
            if s in sums:
                continue
            new_sums.add(s)
            for a in current:
                s = 2 * x + a
                if s in sums or s in new_sums:
                    ok = False
                    break
                new_sums.add(s)
            if not ok:
                continue
            for i, a in enumerate(current):
                for b in current[i:]:
                    s = x + a + b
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
    print("Erdős Problem #241: Find the k=8 jump for B_3 sets (full search)")
    print("  Known jumps k=1..7 at N = 1, 2, 5, 12, 24, 46, 83")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241 ($100 prize)")
    print("Bose-Chowla (1962): (1+o(1))N^{1/3} <= f(N)")
    print("Green (2001): f(N) <= ((7/2)^{1/3}+o(1))N^{1/3} ~ 1.519 N^{1/3}")
    print()

    t0 = time.time()
    for N in range(84, 401):
        res = has_B3_of_size(N, 8)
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