#!/usr/bin/env python3
"""
Erdős Problem #241 generalized — Maximum B_9 set in [1, N] ($100 prize)

Generalization (Bose-Chowla conjecture): max |A| with all r-fold sums distinct
is ~ N^{1/r}. Known only for r=2 (Sidon sets). r=3 is Problem #241.
r=4..8 computed in previous cycles. r=9 (this script): first computation.

Run: python3 ex241_b9set.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time

R = 9


def is_Br_set(A, r=R):
    sums = set()
    for combo in combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def has_Br_of_size(N, k, r=R):
    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]
        if N - start + 1 < k - len(current):
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            s = r * x
            if s in sums:
                continue
            new_sums.add(s)
            for c in range(r - 1, 0, -1):
                base = c * x
                for combo in combinations_with_replacement(current, r - c):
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


def find_max_Br(N, r=R):
    import math
    max_k = int((math.factorial(r) * r * N) ** (1.0 / r)) + 2
    for k in range(max_k, 0, -1):
        result = has_Br_of_size(N, k, r)
        if result:
            return k, result
    return 0, []


def main():
    print("=" * 60)
    print(f"Erdős Problem #241 (generalized): Max B_{R} set in [1, N]")
    print(f"  f_{R}(N) = max |A| with all {R}-fold sums distinct")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241")
    print(f"r=4..8 computed previously. r={R} (this script): first computation.")
    print()

    results = {}
    for N in range(1, 31):
        t0 = time.time()
        k, A = find_max_Br(N)
        dt = time.time() - t0
        results[N] = (k, A)
        if k > 0 and not is_Br_set(A):
            print(f"  ERROR: verification failed for N={N}!")
            return 1
        print(f"N={N:2d}: f_{R}(N)={k}  (time={dt:.2f}s)  set={A}", flush=True)

    print()
    print("Jump points (min N for size k):")
    for k in range(1, 8):
        min_N = None
        for N, (val, _) in results.items():
            if val >= k:
                min_N = N
                break
        print(f"  k={k}: min N = {min_N}")
    return 0


if __name__ == "__main__":
    sys.exit(main())