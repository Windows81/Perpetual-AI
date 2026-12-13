#!/usr/bin/env python3
"""Exact valid-single count after removing a TRIPLE of elements.

For rest A' = A \ {o1,o2,o3}, count all x whose addition to A' preserves B3.
If for every triple the only valid singles are o1,o2,o3 themselves, no
nontrivial 3-swap exists at all.  Measurement only.
Usage: bc_valid_count3.py <setfile> <N> [max_pairs]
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
        import itertools as it2
        news = [3 * x] + [2 * x + a for a in Ap] + \
               [x + a + b for a, b in it2.combinations_with_replacement(Ap, 2)]
        if len(set(news)) != len(news):
            continue
        if any(t in T for t in news):
            continue
        cand.append(x)
    return cand

def main():
    path = sys.argv[1]
    N = int(sys.argv[2])
    max_pairs = int(sys.argv[3]) if len(sys.argv) > 3 else None
    A = load(path)
    k = len(A)
    print(f"{path} |A|={k} N={N}")
    triples = list(itertools.combinations(A, 3))
    total = len(triples)
    if max_pairs is not None:
        triples = triples[:max_pairs]
        print(f"sampling first {len(triples)} of {total} triples...")
    dist = {}
    extra_examples = []
    for idx, (o1, o2, o3) in enumerate(triples):
        Ap = [a for a in A if a != o1 and a != o2 and a != o3]
        cand = valid_singles(Ap, N)
        n_extra = len([x for x in cand if x not in (o1, o2, o3)])
        dist[n_extra] = dist.get(n_extra, 0) + 1
        if n_extra > 0 and len(extra_examples) < 5:
            extra_examples.append(((o1, o2, o3), cand))
        if idx % 100 == 0 and idx > 0:
            print(f"  processed {idx}/{len(triples)}...")
    print(f"distribution of #extra valid singles per triple-removal: {sorted(dist.items())}")
    for (o1, o2, o3), cand in extra_examples:
        print(f"  extra example: removed {o1},{o2},{o3} valid singles {cand}")

if __name__ == "__main__":
    main()