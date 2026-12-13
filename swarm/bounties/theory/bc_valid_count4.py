#!/usr/bin/env python3
"""Exact valid-single count after removing a QUADUPLE of elements.

For rest A' = A \ {o1,o2,o3,o4}, count all x whose addition to A' preserves B3
(FFT correlations as in bc_valid_count.py + exact check).  Any valid
2-swap pair (x,y) must have x valid wrt A', so if for every pair the only
valid singles are o1,o2 themselves, no nontrivial 2-swap exists at all.
Measurement only.
Usage: bc_valid_count4.py <setfile> <N>
"""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bc_valid_count import load, triple_sums, corr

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

def main():
    path = sys.argv[1]
    N = int(sys.argv[2])
    A = load(path)
    quads = list(itertools.combinations(A, 4))
    dist = {}
    extra_examples = []
    for (o1, o2, o3, o4) in quads:
        Ap = [a for a in A if a not in (o1, o2, o3, o4)]
        cand = valid_singles(Ap, N)
        n_extra = len([x for x in cand if x not in (o1, o2, o3, o4)])
        dist[n_extra] = dist.get(n_extra, 0) + 1
        if n_extra > 0 and len(extra_examples) < 5:
            extra_examples.append(((o1, o2, o3, o4), cand))
    print(f"{path} |A|={len(A)} N={N} quads={len(quads)}")
    print(f"distribution of #extra valid singles per 4-removal: {sorted(dist.items())}")
    for e in extra_examples:
        print("  extra example: removed", e[0], "valid singles", e[1])

if __name__ == "__main__":
    main()
