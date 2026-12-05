#!/usr/bin/env python3
"""
Search for first 5-element B_9 set. Only checks k=5.
Known: f_9(4-element jump) = 4, so N >= (that+1) for k=5.
Uses targeted search with prefix [1, 2] and precomputed subset-sum tables
(mset[m] = sums of exactly m elements with replacement) for speed.
"""

from __future__ import annotations
import sys
import time

R = 9


def mset_build(current, r=R):
    mset = [set() for _ in range(r + 1)]
    mset[0].add(0)
    for x in current:
        for m in range(1, r + 1):
            for s in mset[m - 1]:
                mset[m].add(x + s)
    return mset


def mset_add(mset, x, r=R):
    new = [set(s) for s in mset]
    for m in range(1, r + 1):
        for s in new[m - 1]:
            new[m].add(x + s)
    return new


def has_Br_of_size_fixed(N, k, fixed_prefix, r=R):
    current = list(fixed_prefix)
    mset = mset_build(current, r)
    sums = mset[r]
    start = fixed_prefix[-1] + 1 if fixed_prefix else 1

    def backtrack(start, current, mset, sums, remaining):
        if remaining == 0:
            return current[:]
        if N - start + 1 < remaining:
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            for j in range(1, r + 1):
                base = j * x
                for s in mset[r - j]:
                    v = base + s
                    if v in sums or v in new_sums:
                        ok = False
                        break
                    new_sums.add(v)
                if not ok:
                    break
            if not ok:
                continue
            current.append(x)
            new_mset = mset_add(mset, x, r)
            res = backtrack(x + 1, current, new_mset, sums | new_sums, remaining - 1)
            if res:
                return res
            current.pop()
        return None
    return backtrack(start, current, mset, sums, k - len(fixed_prefix))


def is_Br_set(A, r=R):
    sums = set()
    from itertools import combinations_with_replacement
    for combo in combinations_with_replacement(A, r):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def main():
    print("=" * 60)
    print(f"Searching for first 5-element B_{R} set (k=5) [optimized]")
    print("Known: f_9(4-jump) = 4, so N >= 5-jump")
    print("=" * 60)
    print()
    t0 = time.time()
    for N in range(251, 2001):
        result = has_Br_of_size_fixed(N, 5, [1, 2])
        dt = time.time() - t0
        if result:
            assert is_Br_set(result), f"Verification failed for {result}"
            print(f"FOUND: f_{R}({N}) = 5, set = {result}  (elapsed={dt:.2f}s)")
            print(f"B_{R} first-found sequence: 1, 2, 11, {N} (minimality not proven)")
            return 0
        if N % 50 == 0 or N <= 60:
            print(f"  N={N}: no 5-element B_{R} set with prefix [1,2]  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 5-element B_{R} set found for N <= 2000  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())