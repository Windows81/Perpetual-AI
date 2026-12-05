#!/usr/bin/env python3
"""
Search for first 4-element B_7 set. Only checks k=4.
Known: f_7(9..30) = 3, so N >= 31 for k=4.
Uses targeted search with prefix [1, 2].
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def has_B7_of_size_fixed(N, k, fixed_prefix):
    """Check if there's a B_7 set of size k in {1,...,N} starting with fixed_prefix."""
    current = list(fixed_prefix)
    sums = set()
    for combo in combinations_with_replacement(current, 7):
        s = sum(combo)
        if s in sums:
            return None
        sums.add(s)

    start = fixed_prefix[-1] + 1 if fixed_prefix else 1

    def backtrack(start, current, sums, remaining):
        if remaining == 0:
            return current[:]

        if N - start + 1 < remaining:
            return None

        for x in range(start, N + 1):
            new_sums = set()
            ok = True

            for c in range(7, 0, -1):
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
            res = backtrack(x + 1, current, sums, remaining - 1)
            if res:
                return res
            sums.difference_update(new_sums)
            current.pop()

        return None

    return backtrack(start, current, sums, k - len(fixed_prefix))


def is_B7_set(A):
    sums = set()
    for combo in combinations_with_replacement(A, 7):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print("Searching for first 4-element B_7 set (k=4)")
    print("Known: f_7(9..30) = 3, so N >= 31")
    print("=" * 60)
    print()

    t0 = time.time()
    for N in range(31, 201):
        result = has_B7_of_size_fixed(N, 4, [1, 2])
        dt = time.time() - t0
        if result:
            assert is_B7_set(result), f"Verification failed for {result}"
            print(f"FOUND: f_7({N}) = 4, set = {result}  (elapsed={dt:.2f}s)")
            print(f"B_7 jump sequence: 1, 2, 9, {N}")
            return 0
        if N % 5 == 0 or N <= 35:
            print(f"  N={N}: no 4-element B_7 set with prefix [1,2]  (elapsed={dt:.2f}s)", flush=True)

    print(f"No 4-element B_7 set found for N <= 200  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())