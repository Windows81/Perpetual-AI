#!/usr/bin/env python3
"""
Search for first 5-element B_6 set. Only checks k=5 (we know f_6(N)=4 for N<=30).
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def has_B6_of_size(N, k):
    """Check if there's a B_6 set of size k in {1,...,N}. Uses backtracking."""

    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]

        if N - start + 1 < k - len(current):
            return None

        for x in range(start, N + 1):
            new_sums = set()
            ok = True

            s = 6 * x
            if s in sums:
                continue
            new_sums.add(s)

            for c in range(5, 0, -1):
                base = c * x
                for combo in combinations_with_replacement(current, 6 - c):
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


def is_B6_set(A):
    sums = set()
    for combo in combinations_with_replacement(A, 6):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print("Searching for first 5-element B_6 set (k=5)")
    print("Known: f_6(29..30) = 4, so N >= 31")
    print("=" * 60)
    print()

    t0 = time.time()
    for N in range(31, 101):
        result = has_B6_of_size(N, 5)
        dt = time.time() - t0
        if result:
            assert is_B6_set(result), f"Verification failed for {result}"
            print(f"FOUND: f_6({N}) = 5, set = {result}  (elapsed={dt:.2f}s)")
            print(f"B_6 jump sequence: 1, 2, 8, 29, {N}")
            return 0
        print(f"  N={N}: no 5-element B_6 set  (elapsed={dt:.2f}s)", flush=True)

    print(f"No 5-element B_6 set found for N <= 100  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())