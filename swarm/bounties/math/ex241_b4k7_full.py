#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized r=4) — Full prefix-free k=7 jump search for B₄ ($100 prize).

Soundness (WLOG min element = 1): any B_r set A with min a1>1 translates to
A' = {x - (a1-1) : x in A}, whose max is <= max(A)-1 <= N-1 and whose r-sums
are shifted by r*(a1-1), so distinctness is preserved. Hence a k-element B_r set
exists in [1,N] iff one exists in [1,N] containing 1. We therefore FIX the first
element = 1 and only extend from there. This is a strict, sound improvement over
the "full prefix-free" scripts (fixed_prefix=None) which re-search sets without 1.

Known: f₄ k=6 jump = 101 exact (unconditional, ex241_b4k6.py).
Conditional k=7 jump = 223 with prefix [1,2] (ex241_b4k7_cond.py).
True k=7 jump range: [107, 223] (full prefix-free ruled out N=102..106).

This script rules out 7-element B₄ sets for N = 107, 108, ... (full, unconditional),
narrowing the true jump range toward an exact value.

Closest known result (erdosproblems.com/241, fetched live):
    Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N); known exactly only for r=2.
    $100 prize for the base problem.

Run: python3 ex241_b4k7_full.py
"""

from __future__ import annotations
import sys
import time

R = 4
K = 7


def mset_build(current, r=R):
    """mset[m] = set of sums of exactly m elements (with replacement) from current."""
    mset = [set() for _ in range(r + 1)]
    mset[0].add(0)
    for x in current:
        for m in range(1, r + 1):
            for s in mset[m - 1]:
                mset[m].add(x + s)
    return mset


def mset_add(mset, x, r=R):
    """Return new mset after adding x (does not mutate input)."""
    new = [set(s) for s in mset]
    for m in range(1, r + 1):
        for s in new[m - 1]:
            new[m].add(x + s)
    return new


def has_Br_of_size(N, k, r=R):
    """
    Full backtracking search for a k-element B_r set in [1,N].
    WLOG first element = 1 (sound by translation, see module docstring).
    Uses precomputed subset-sum tables (mset).
    """
    current = [1]
    mset = mset_build(current, r)
    sums = mset[r]
    start = 2

    def backtrack(start, current, mset, sums, remaining):
        if remaining == 0:
            return current[:]
        if N - start + 1 < remaining:
            return None
        for x in range(start, N + 1):
            new_sums = set()
            ok = True
            # j copies of x plus (r-j) elements from current, j=1..r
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

    return backtrack(start, current, mset, sums, k - len(current))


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
    print("=" * 66)
    print(f"Erdős #241 generalized r={R}: FULL prefix-free k={K} jump search for B_{R} (unconditional)")
    print("  Sound reduction: WLOG min element = 1 (translation preserves B_r, max non-increasing).")
    print("  First element fixed = 1; only sets containing 1 are searched.")
    print("  Known: k=6 jump = 101 exact. Conditional k=7 jump = 223 (prefix [1,2]).")
    print("  Full prefix-free ruled out N=102..106. True k=7 jump range: [107, 223].")
    print("  Source: https://erdosproblems.com/241 ($100 prize, base problem).")
    print("=" * 66)
    print()

    t0 = time.time()
    for N in range(107, 601):
        res = has_Br_of_size(N, K, R)
        dt = time.time() - t0
        if res:
            assert is_Br_set(res, R), f"Verification failed for {res}"
            print(f"FOUND: f_{R}({N}) = 7, set = {res}  (elapsed={dt:.2f}s)")
            print(f"B_{R} jump sequence: 1, 2, 6, 16, 42, 101, {N}")
            return 0
        if N % 10 == 0 or N <= 112:
            print(f"  N={N}: no 7-element B_{R} set (full, unconditional)  (elapsed={dt:.2f}s)", flush=True)
    print(f"No 7-element B_{R} set found for N <= 600 (full, unconditional)  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
