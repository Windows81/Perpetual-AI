#!/usr/bin/env python3
"""
Erdős Problem #241 — Extend exact f(N) for B_3 sets beyond N=30 ($100 prize)

The base script (ex241_b3set.py) computed exact f(N) for N=5..30 and found
the jump points k=1..5 at N=1,2,5,12,24, with k=6 requiring N>=31.
This script finds the first 6-element B_3 set (full, prefix-free search) and
computes exact f(N) for N=31..60, proving each value optimal by exhaustive
backtracking (no prefix restriction).

Run: python3 ex241_b3k6.py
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


def find_max_B3(N):
    max_k = int((18 * N) ** (1 / 3)) + 2
    for k in range(max_k, 0, -1):
        result = has_B3_of_size(N, k)
        if result:
            return k, result
    return 0, []


def main():
    print("=" * 60)
    print("Erdős Problem #241: Extend exact f(N) for B_3 sets, N=31..60")
    print("  Full prefix-free backtracking (no [1,2] assumption)")
    print("=" * 60)
    print()

    results = {}
    for N in range(31, 61):
        t0 = time.time()
        k, A = find_max_B3(N)
        dt = time.time() - t0
        results[N] = (k, A)
        if k > 0 and not is_B3_set(A):
            print(f"  ERROR: verification failed for N={N}!")
            return 1
        print(f"N={N:2d}: f(N)={k}  (time={dt:.2f}s)  set={A}", flush=True)

    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    for N, (k, A) in results.items():
        print(f"  f({N}) = {k}  ({k / N ** (1 / 3):.3f} * N^(1/3))  {A}")

    print()
    print("Jump points (min N for size k):")
    for k in range(1, 8):
        min_N = None
        for N, (val, _) in results.items():
            if val >= k:
                min_N = N
                break
        if min_N is not None:
            print(f"  k={k}: min N = {min_N} (in 31..60)")
    return 0


if __name__ == "__main__":
    sys.exit(main())