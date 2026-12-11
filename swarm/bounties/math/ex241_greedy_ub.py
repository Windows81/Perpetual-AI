#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized B_r) — greedy upper-bound witnesses for k=6.

Greedy: start A={1}; repeatedly append the smallest x > max(A) such that
A+{x} remains a B_r set (all r-fold sums, repetitions allowed, distinct).
Also randomized variants (skip the smallest feasible x with some probability)
to hunt for a smaller max element.

Any B_r 6-set found proves the exact jump (min N for a B_r 6-set) is <= max(A).
Combined with the exhaustive lower bounds (no 6-set for N <= L), this brackets
the exact jump in (L, max(A)].

Usage: python3 ex241_greedy_ub.py [r] [k] [trials]
"""

from __future__ import annotations

import itertools
import random
import sys
import time


def rsums(A, r):
    out = {0}
    for _ in range(r):
        out = {a + s for a in A for s in out}
    return out


def _combos(n, r):
    return len(list(itertools.combinations_with_replacement(range(n), r)))


def is_Br(A, r):
    return len(rsums(A, r)) == _combos(len(A), r)


def greedy(r, k, rng=None, skip_p=0.0, x_max=100000):
    A = [1]
    sums = rsums(A, r)
    mset = [set() for _ in range(r + 1)]
    mset[0] = {0}
    for x in A:
        for m in range(1, r + 1):
            mset[m] |= {x + s for s in list(mset[m - 1])}
    while len(A) < k:
        x = A[-1] + 1
        placed = False
        while x <= x_max:
            new = set()
            ok = True
            for j in range(1, r + 1):
                for s in mset[r - j]:
                    v = j * x + s
                    if v in sums or v in new:
                        ok = False
                        break
                    new.add(v)
                if not ok:
                    break
            if ok:
                if rng is not None and rng.random() < skip_p and len(A) > 1:
                    x += 1
                    continue
                for m in range(1, r + 1):
                    mset[m] |= {x + s for s in list(mset[m - 1])}
                sums |= new
                A.append(x)
                placed = True
                break
            x += 1
        if not placed:
            return A, False
    return A, True


def main():
    r = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    trials = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    t0 = time.time()

    A, ok = greedy(r, k)
    print(f"r={r} k={k} greedy: {'OK' if ok else 'FAIL'} A={A} max={A[-1] if A else None}")
    assert ok and is_Br(A, r), "greedy produced invalid set!"
    best = list(A)

    rng = random.Random(12345 + r * 100 + k)
    for t in range(trials):
        A2, ok2 = greedy(r, k, rng=rng, skip_p=0.25)
        if ok2 and A2[-1] < best[-1]:
            assert is_Br(A2, r)
            best = list(A2)
            print(f"  trial {t}: better A={A2} max={A2[-1]}")
    print(f"r={r} k={k} BEST greedy witness: A={best} max={best[-1]} "
          f"(exact jump <= {best[-1]})  [{time.time()-t0:.1f}s, {trials} rand trials]")


if __name__ == "__main__":
    main()
