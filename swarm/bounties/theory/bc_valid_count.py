#!/usr/bin/env python3
"""Exact count of valid single additions after removing one element.

For rest set A' (B3), candidate x is valid iff
  (x + pair-sums(A')) disjoint from triple-sums(A'),
  (2x + A') disjoint from triple-sums(A'), 3x not a triple-sum,
  and the new sums are internally distinct.
Conditions 1-3 are cross-correlations computable by FFT.  Candidates passing
them are then checked exactly (internal distinctness + direct sums).
Measurement only.
"""
import itertools, sys
import numpy as np

def load(path):
    return [int(x) for x in open(path).read().split()]

def pair_sums(Ap):
    return {a + b for a, b in itertools.combinations_with_replacement(Ap, 2)}

def triple_sums(Ap):
    return {a + b + c for a, b, c in itertools.combinations_with_replacement(Ap, 3)}

def corr(Aind, Tind, N):
    """C[x] = sum_s Aind[s] * Tind[x+s] for x=1..N, via FFT convolution."""
    L1 = len(Aind)
    size = 1
    while size < L1 + len(Tind):
        size *= 2
    Ar = Aind[::-1]
    conv = np.fft.irfft(np.fft.rfft(Ar, size) * np.fft.rfft(Tind, size), size)
    # conv[L1-1+x] for x=0..N
    return np.rint(conv[L1 - 1: L1 - 1 + N + 1]).astype(int)

def main():
    path = sys.argv[1]
    N = int(sys.argv[2])
    A = load(path)
    k = len(A)
    total = 0
    print(f"{path} |A|={k} N={N}")
    for o in A:
        Ap = [a for a in A if a != o]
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
        cand = []
        Apset = set(Ap)
        for x in range(1, N + 1):
            if x in Apset:
                continue
            if C1[x] != 0 or C2[2 * x] != 0 or (3 * x) in T:
                continue
            # exact internal-distinctness check
            news = [3 * x] + [2 * x + a for a in Ap] + \
                   [x + a + b for a, b in itertools.combinations_with_replacement(Ap, 2)]
            if len(set(news)) != len(news):
                continue
            if any(t in T for t in news):
                continue
            cand.append(x)
        total += len(cand)
        print(f"  out={o:6d}: valid additions={len(cand):4d} {cand[:25]}")
    print(f"TOTAL valid swaps (all outs): {total}; per-out avg {total/k:.2f}")

if __name__ == "__main__":
    main()
