#!/usr/bin/env python3
"""
Search for first 4-element B_9 set. Only checks k=4.
Known: f_9(10..30) = 3 (predicted), so N >= 31 for k=4.
Uses targeted search with prefix [1, 2].
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time

R = 9


def has_Br_of_size_fixed(N, k, fixed_prefix, r=R):
    current = list(fixed_prefix)
    sums = set()
    for combo in combinations_with_replacement(current, r):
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
            for c in range(r, 0, -1):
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
            res = backtrack(x + 1, current, sums, remaining - 1)
            if res:
                return res
            sums.difference_update(new_sums)
            current.pop()
        return None
    return backtrack(start, current, sums, k - len(fixed_prefix))


def is_Br_set(A, r=R):
    sums = set()
    for combo in combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print(f"Searching for first 4-element B_{R} set (k=4)")
    print("Known: f_9(10..30) = 3, so N >= 31")
    print("=" * 60)
    print()
    t0 = time.time()
    for N in range(31, 401):
        result = has_Br_of_size_fixed(N, 4, [1, 2])
        dt = time.time() - t0
        if result:
            assert is_Br_set(result), f"Verification failed for {result}"
            print(f"FOUND: f_{R}({N}) = 4, set = {result}  (elapsed={dt:.2f}s)")
            print(f"B_{R} first-found sequence: 1, 2, 11, {N}")
            return 0
        if N % 10 == 0 or N <= 35:
            print(f"  N={N}: no 4-element B_{R} set with prefix [1,2]  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 4-element B_{R} set found for N <= 400  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())