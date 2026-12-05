#!/usr/bin/env python3
"""
Erdős Problem #241 generalized — Maximum B_r set in [1, N] ($100 prize)

Problem statement (from erdosproblems.com/241, fetched live):
    Let f(N) be the maximum size of A ⊆ {1,...,N} such that the sums
    a+b+c with a,b,c ∈ A are all distinct (aside from trivial coincidences).
    Is it true that f(N) ~ N^{1/3}?

Generalization (Bose-Chowla conjecture): maximum size with all r-fold sums
distinct is ~ N^{1/r}. Known only for r=2 (Sidon sets). r=3 is Problem #241.
r=4 was computed in ex241_b4set.py. r=5 (and beyond) is essentially unexplored.

This script computes EXACT maximum B_r set sizes for small N by backtracking,
for r=4 (extending previous work to find f_4(N)=5) and r=5 (new).

A B_r set is a set where all sums of r elements (with repetitions allowed)
are distinct, up to trivial permutations.

Run: python3 ex241_brset.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def is_Br_set(A, r):
    """Check if A is a B_r set: all sums of r elements (with replacement) are distinct."""
    sums = set()
    for combo in combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def has_Br_of_size(N, k, r):
    """Check if there's a B_r set of size k in {1,...,N}. Uses backtracking."""

    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]

        if N - start + 1 < k - len(current):
            return None

        for x in range(start, N + 1):
            # Compute all new sums involving x with current elements.
            # A sum involving x looks like: c*x + sum of (r-c) elements from current,
            # where c ranges from 1 to r (number of times x appears).
            new_sums = set()
            ok = True

            # c = r: r*x
            s = r * x
            if s in sums:
                continue
            new_sums.add(s)

            # c = r-1 down to 1: c*x + (r-c) elements from current (with replacement)
            # We iterate over all combinations of (r-c) elements from current
            for c in range(r - 1, 0, -1):
                num_from_current = r - c
                base = c * x
                # Generate all combinations_with_replacement of num_from_current from current
                for combo in combinations_with_replacement(current, num_from_current):
                    s = base + sum(combo)
                    if s in sums or s in new_sums:
                        ok = False
                        break
                    new_sums.add(s)
                if not ok:
                    break

            if not ok:
                continue

            # All checks passed, recurse
            current.append(x)
            sums.update(new_sums)
            res = backtrack(x + 1, current, sums)
            if res:
                return res
            sums.difference_update(new_sums)
            current.pop()

        return None

    return backtrack(1, [], set())


def find_max_Br(N, r):
    """Find maximum k such that B_r set of size k exists in [1, N]."""
    # Upper bound: C(k+r-1, r) <= r*N + 1 (pigeonhole on sums, max sum = r*N)
    # Approximate: k^r / r! <= r*N -> k <= (r!*r*N)^(1/r)
    import math
    max_k = int((math.factorial(r) * r * N) ** (1.0 / r)) + 2

    for k in range(max_k, 0, -1):
        result = has_Br_of_size(N, k, r)
        if result:
            return k, result
    return 0, []


def find_min_N_for_size(target_k, r, max_N=200):
    """Find minimum N such that a B_r set of size target_k exists in [1, N]."""
    for N in range(target_k, max_N + 1):
        k, A = find_max_Br(N, r)
        if k >= target_k:
            return N, A
    return None, None


def main():
    print("=" * 60)
    print("Erdős Problem #241 (generalized): Max B_r set in [1, N]")
    print("  f_r(N) = max |A| ⊆ {1..N} with all r-fold sums distinct")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241")
    print("Bose-Chowla conjecture: max |A| with all r-fold sums distinct ~ N^{1/r}")
    print("Known only for r=2 (Sidon sets). r=3 is Problem #241.")
    print("r=4 was computed previously (ex241_b4set.py).")
    print("r=5 (and beyond) is essentially unexplored for exact small values.")
    print()

    # === Extend B_4 search to find f_4(N) = 5 ===
    print("-" * 60)
    print("Extending B_4 search to find f_4(N) = 5 (previous: f_4(40) = 4)")
    print("-" * 60)
    print()

    # First re-verify known values quickly
    known = {1: 1, 2: 2, 5: 2, 6: 3, 15: 3, 16: 4, 40: 4}
    for N, expected_k in sorted(known.items()):
        k, A = find_max_Br(N, 4)
        status = "✓" if k == expected_k else "✗ MISMATCH"
        print(f"  f_4({N}) = {k} (expected {expected_k}) {status}  {A}")

    print()
    print("Searching for f_4(N) = 5 (minimum N for 5-element B_4 set)...")
    print("  Known: f_4(40) = 4, so N >= 41")
    print()

    t0 = time.time()
    min_N_5, A_5 = find_min_N_for_size(5, 4, max_N=100)
    dt = time.time() - t0

    if min_N_5:
        print(f"  FOUND: f_4({min_N_5}) = 5, set = {A_5}  (time={dt:.2f}s)")
    else:
        print(f"  No 5-element B_4 set found for N <= 100  (time={dt:.2f}s)")
        print(f"  Therefore f_4(N) = 4 for all N <= 100")

    print()

    # === B_5: completely new computation ===
    print("-" * 60)
    print("B_5 sets: exact f_5(N) for small N (new computation)")
    print("-" * 60)
    print()

    results_5 = {}
    for N in range(1, 21):
        t0 = time.time()
        k, A = find_max_Br(N, 5)
        dt = time.time() - t0
        results_5[N] = (k, A)
        if k > 0 and not is_Br_set(A, 5):
            print(f"  ERROR: verification failed for N={N}!")
            return 1
        print(f"N={N:2d}: f_5(N)={k}  (time={dt:.2f}s)  set={A}")

    print()
    print("=" * 60)
    print("B_5 Summary")
    print("=" * 60)
    for N, (k, A) in results_5.items():
        print(f"  f_5({N}) = {k}  {A}")

    # Jump points for B_5
    print()
    print("B_5 Jump points (min N for size k):")
    for k in range(1, 5):
        min_N = None
        for N, (val, _) in results_5.items():
            if val >= k:
                min_N = N
                break
        print(f"  k={k}: min N = {min_N}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
