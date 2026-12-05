#!/usr/bin/env python3
"""
Extend B_5 search to find f_5(N) = 4 (minimum N for 4-element B_5 set).
Previous: f_5(20) = 3, so N >= 21.
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def has_B5_of_size(N, k):
    """Check if there's a B_5 set of size k in {1,...,N}. Uses backtracking."""

    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]

        if N - start + 1 < k - len(current):
            return None

        for x in range(start, N + 1):
            new_sums = set()
            ok = True

            # c = 5: 5*x
            s = 5 * x
            if s in sums:
                continue
            new_sums.add(s)

            # c = 4 down to 1: c*x + (5-c) elements from current
            for c in range(4, 0, -1):
                base = c * x
                for combo in combinations_with_replacement(current, 5 - c):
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


def is_B5_set(A):
    sums = set()
    for combo in combinations_with_replacement(A, 5):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print("B_5 extension: finding f_5(N) = 4 (minimum N for 4-element B_5 set)")
    print("=" * 60)
    print()
    print("Known: f_5(20) = 3, so N >= 21")
    print()

    t0 = time.time()
    for N in range(21, 101):
        result = has_B5_of_size(N, 4)
        dt = time.time() - t0
        if result:
            # Verify
            assert is_B5_set(result), f"Verification failed for {result}"
            print(f"FOUND: f_5({N}) = 4, set = {result}  (elapsed={dt:.2f}s)")
            print(f"B_5 jump sequence: 1, 2, 7, {N}")
            return 0
        else:
            if N % 5 == 0 or N <= 25:
                print(f"  N={N}: no 4-element B_5 set  (elapsed={dt:.2f}s)")

    print(f"No 4-element B_5 set found for N <= 100  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
