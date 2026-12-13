#!/usr/bin/env python3
"""Density scan at q=47 (N=103823) with vectorised candidate filter.

For subsets of the family-best BC q=47 set (drop largest elements), count
extra valid single additions per 1-removal (excluding removed element).
Nontrivial extras = mean extra minus (#dropped elements), i.e. additions
beyond the set's own missing BC elements.  Measurement only.
"""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bc_valid_count import triple_sums, corr

def valid_singles_fast(Ap, N):
    T = triple_sums(Ap)
    P2 = np.zeros(2 * N + 1)
    for a in Ap:
        for b in Ap:
            P2[a + b] += 1
    Tind = np.zeros(3 * N + 1)
    for t in T:
        Tind[t] = 1
    Aind = np.zeros(N + 1)
    for a in Ap:
        Aind[a] = 1
    C1 = corr(P2, Tind, N)
    C2 = corr(Aind, Tind, 2 * N)
    idx = np.arange(1, N + 1)
    mask = (C1[1:] == 0) & (C2[2 * idx] == 0) & (Tind[3 * idx] == 0) & (Aind[idx] == 0)
    cand = []
    Tset = T
    for x in idx[mask]:
        x = int(x)
        news = [3 * x] + [2 * x + a for a in Ap] + \
               [x + a + b for a, b in itertools.combinations_with_replacement(Ap, 2)]
        if len(set(news)) != len(news):
            continue
        if any(t in Tset for t in news):
            continue
        cand.append(x)
    return cand

def scan(name, A, N, dropped):
    A = sorted(A); k = len(A)
    extras = []
    for o in A:
        Ap = [a for a in A if a != o]
        c = valid_singles_fast(Ap, N)
        extras.append(len([x for x in c if x != o]))
    dens = k / N ** (1/3)
    print(f"{name}: k={k} density={dens:.3f} dropped={dropped} "
          f"extra/removal mean={np.mean(extras):.2f} min={min(extras)} max={max(extras)} "
          f"nontrivial~{np.mean(extras)-dropped:.2f}")
    sys.stdout.flush()

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    A47 = [int(x) for x in open(os.path.join(root, "bc_family_best_q47.txt")).read().split()]
    N = 103823
    for m in (47, 44, 41, 38, 35, 32, 29):
        scan(f"BC q47 subset m={m}", A47[:m], N, 47 - m)

if __name__ == "__main__":
    main()