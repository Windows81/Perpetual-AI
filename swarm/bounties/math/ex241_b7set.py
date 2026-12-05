#!/usr/bin/env python3
"""
Erdős Problem #241 generalized — Maximum B_7 set in [1, N] ($100 prize)

Problem statement (from erdosproblems.com/241, fetched live):
    Let f(N) be the maximum size of A ⊆ {1,...,N} such that the sums
    a+b+c with a,b,c ∈ A are all distinct (aside from trivial coincidences).
    Is it true that f(N) ~ N^{1/3}?

Generalization (Bose-Chowla conjecture): max |A| with all r-fold sums distinct
is ~ N^{1/r}. Known only for r=2 (Sidon sets). r=3 is Problem #241.
r=4, r=5, r=6 computed in previous cycles. r=7 (this script): first computation.

Run: python3 ex241_b7set.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def is_B7_set(A):
    """Check if A is a B_7 set: all sums of 7 elements (with replacement) are distinct."""
    sums = set()
    for combo in combinations_with_replacement(A, 7):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def has_B7_of_size(N, k):
    """Check if there's a B_7 set of size k in {1,...,N}. Uses backtracking."""

    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]

        if N - start + 1 < k - len(current):
            return None

        for x in range(start, N + 1):
            new_sums = set()
            ok = True

            # c = 7: 7*x
            s = 7 * x
            if s in sums:
                continue
            new_sums.add(s)

            # c = 6 down to 1: c*x + (7-c) elements from current
            for c in range(6, 0, -1):
                base = c * x
                for combo in combinations_with_replacement(current, 7 - c):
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


def find_max_B7(N):
    """Find maximum k such that B_7 set of size k exists in [1, N]."""
    import math
    max_k = int((math.factorial(7) * 7 * N) ** (1.0 / 7)) + 2
    for k in range(max_k, 0, -1):
        result = has_B7_of_size(N, k)
        if result:
            return k, result
    return 0, []


def main():
    print("=" * 60)
    print("Erdős Problem #241 (generalized): Max B_7 set in [1, N]")
    print("  f_7(N) = max |A| ⊆ {1..N} with all 7-fold sums distinct")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241")
    print("Bose-Chowla conjecture: max with all r-fold sums distinct ~ N^{1/r}")
    print("Known only for r=2 (Sidon sets). r=3 is Problem #241.")
    print("r=4, r=5, r=6 computed in previous cycles. r=7 (this script): first computation.")
    print()

    results = {}
    for N in range(1, 31):
        t0 = time.time()
        k, A = find_max_B7(N)
        dt = time.time() - t0
        results[N] = (k, A)
        if k > 0 and not is_B7_set(A):
            print(f"  ERROR: verification failed for N={N}!")
            return 1
        print(f"N={N:2d}: f_7(N)={k}  (time={dt:.2f}s)  set={A}", flush=True)

    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    for N, (k, A) in results.items():
        print(f"  f_7({N}) = {k}  ({k/N**(1/7):.3f} * N^(1/7))  {A}")

    # Jump points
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