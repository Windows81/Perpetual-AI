#!/usr/bin/env python3
"""
Exact computation of ex_3(n, K_4^3) — Erdős Problem #500 ($500 prize)
via Mixed Integer Linear Programming (HiGHS backend, scipy.optimize.milp).

Problem statement (erdosproblems.com/500, fetched live):
  "What is ex_3(n,K_4^3)? That is, the largest number of 3-edges which can
  be placed on n vertices so that there exists no K_4^3, a set of 4 vertices
  which is covered by all 4 possible 3-edges."

ILP formulation:
  Variables x_t in {0,1} for each triple t in C(n,3).
  Maximize sum_t x_t
  Subject to: for each 4-set S, sum_{t subset S, |t|=3} x_t <= 3
  (no K_4^3: at most 3 of the 4 triples on any 4 vertices)

This proves exact optimality via HiGHS branch-and-bound, replacing the
previous Python backtracking which timed out at n=8.

Run:  python3 ex3_k43_milp.py [n_max]
Default n_max=8.
"""

from __future__ import annotations

from itertools import combinations
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def solve(n):
    T = list(combinations(range(n), 3))
    m = len(T)
    idx = {t: i for i, t in enumerate(T)}
    rows = []
    for S in combinations(range(n), 4):
        row = np.zeros(m)
        for t in combinations(S, 3):
            row[idx[t]] = 1.0
        rows.append(row)
    A = np.array(rows)
    constraints = LinearConstraint(A, -np.inf, 3.0 * np.ones(len(rows)))
    integrality = np.ones(m)
    bounds = Bounds(0.0, 1.0)
    c = -np.ones(m)
    t0 = time.time()
    res = milp(c=c, constraints=constraints, integrality=integrality, bounds=bounds)
    dt = time.time() - t0
    val = int(round(-res.fun)) if res.fun is not None else None
    chosen = [T[i] for i in range(m) if res.x is not None and res.x[i] > 0.5]
    # verify K_4^3-free
    present = set(chosen)
    free = all(
        sum(1 for t in combinations(S, 3) if t in present) != 4
        for S in combinations(range(n), 4)
    )
    return val, chosen, free, dt, res.status, res.message


def turan_construction(n):
    from fractions import Fraction
    k = n // 3
    r = n % 3
    if r == 0:
        val = Fraction(5, 2) * k**3 - Fraction(3, 2) * k**2
    elif r == 1:
        val = Fraction(5, 2) * k**3 + k**2 - Fraction(k, 2)
    else:
        val = Fraction(5, 2) * k**3 + Fraction(7, 2) * k**2 + k
    return int(val)


def main():
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    print("=" * 60)
    print("ex_3(n, K_4^3): Erdős Problem #500 ($500 prize)")
    print("  MILP (HiGHS) exact solver")
    print("=" * 60)
    print()
    allok = True
    for n in range(4, n_max + 1):
        val, chosen, free, dt, status, msg = solve(n)
        tb = turan_construction(n)
        ok_size = len(chosen) == val
        ok = ok_size and free and status == 0
        allok = allok and ok
        print(f"n={n}: ex_3 = {val}  (chosen={len(chosen)}, free={free}, "
              f"TuranLB={tb}, exact={'YES' if val == tb else 'NO (above LB)'}, "
              f"{dt:.2f}s, status={status})")
        if n <= 8:
            print(f"      extremal: {sorted(chosen)}")
    print()
    print("=" * 60)
    print("ALL VERIFIED" if allok else "VERIFICATION FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
