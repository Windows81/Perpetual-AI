#!/usr/bin/env python3
"""Valid-addition count per single removal, scanned over density.

For a B3 set A and universe N, for each o in A count the x in [1,N] whose
addition to A\\{o} preserves B3 (FFT correlations + exact check), excluding
x=o itself.  Reports mean/max extra counts per set.  Sets tested:
  - subsets of the family-best BC q=31 set (drop largest elements),
  - the annealed sets in b3_anneal_results.txt (N=30000 embedding).
Measurement only.
"""
import itertools, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bc_valid_count import triple_sums, corr

def valid_singles(Ap, N):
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
    Apset = set(Ap)
    cand = []
    for x in range(1, N + 1):
        if x in Apset:
            continue
        if C1[x] != 0 or C2[2 * x] != 0 or (3 * x) in T:
            continue
        news = [3 * x] + [2 * x + a for a in Ap] + \
               [x + a + b for a, b in itertools.combinations_with_replacement(Ap, 2)]
        if len(set(news)) != len(news):
            continue
        if any(t in T for t in news):
            continue
        cand.append(x)
    return cand

def scan(name, A, N):
    A = sorted(A)
    k = len(A)
    extras = []
    for o in A:
        Ap = [a for a in A if a != o]
        c = valid_singles(Ap, N)
        extras.append(len([x for x in c if x != o]))
    dens = k / N ** (1/3)
    print(f"{name:40s} k={k:2d} N={N} k/N^(1/3)={dens:.3f} "
          f"extra-valid per removal: mean={np.mean(extras):8.2f} min={min(extras)} max={max(extras)}")
    sys.stdout.flush()
    return extras

def main():
    # BC subsets: drop largest elements of family-best q31
    A31 = [int(x) for x in open("swarm/bounties/theory/bc_family_best_q31.txt").read().split()]
    N31 = 29791
    for m in (31, 30, 28, 26, 24, 22, 20):
        scan(f"BC q31 subset (drop largest) m={m}", A31[:m], N31)
    # annealed sets from results file
    txt = open("swarm/bounties/theory/b3_anneal_results.txt").read()
    for b in txt.split("==="):
        m = re.search(r"SET((?:\s+\d+)+)", b)
        if not m:
            continue
        hdr = b.strip().splitlines()[0] if b.strip() else "?"
        A = [int(x) for x in m.group(1).split()]
        scan(f"annealed {hdr}", A, 30000)

if __name__ == "__main__":
    main()