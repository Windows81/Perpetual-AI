#!/usr/bin/env python3
"""Exhaustive 1-swap diagnostic for a B3 set file.

For every out-element o and every candidate x in [1,N]\\A, compute E20 after
the swap by vectorised Fourier sums; collect swaps improving E20, then check
B3-validity of improving swaps (in increasing E20 order) against the triple
sum set.  Reports: number of improving swaps (valid or not), best valid
improving swap, and whether the set is a 1-swap local minimum.  Measurement.
"""
import itertools, os, sys
import numpy as np

def load(path):
    return [int(x) for x in open(path).read().split()]

def triple_sums(A):
    return {a + b + c for a, b, c in itertools.combinations_with_replacement(A, 3)}

def sums_involving(rest, o):
    s = {3 * o}
    for a in rest:
        s.add(2 * o + a)
    for a, b in itertools.combinations_with_replacement(rest, 2):
        s.add(o + a + b)
    return s

def valid_addition(Srem, rest, x):
    news = []
    news.append(3 * x)
    for a in rest:
        news.append(2 * x + a)
    for a, b in itertools.combinations_with_replacement(rest, 2):
        news.append(x + a + b)
    if len(set(news)) != len(news):
        return False
    return all(v not in Srem for v in news)

def main():
    path = sys.argv[1]
    N = int(sys.argv[2])
    A = load(path)
    k = len(A)
    v = round(N ** (16 / 17)); Mg = 2 * N + v
    r = np.arange(1, 21)
    # phases for all x=1..N : (N,20) complex
    ph = np.exp(2j * np.pi * np.outer(np.arange(1, N + 1), r) / Mg)
    def hats_of(elems):
        return ph[np.array(elems) - 1].sum(axis=0)
    H = hats_of(A)
    E20cur = 2 * np.sum(np.abs(H) ** 4) / k ** 4
    S = triple_sums(A)
    assert len(S) == k * (k + 1) * (k + 2) // 6, "input not B3"
    print(f"file={path} |A|={k} N={N} Mg={Mg} current E20={E20cur:.6f}")
    improving = []  # (E20, out, x)
    Aset = set(A)
    for o in A:
        base = H - ph[o - 1]
        cand = base[None, :] + ph  # (N,20)
        E = 2 * np.sum(np.abs(cand) ** 4, axis=1) / k ** 4
        idx = np.nonzero(E < E20cur - 1e-12)[0]
        for i in idx:
            x = int(i + 1)
            if x in Aset:
                continue
            improving.append((float(E[i]), o, x))
    improving.sort()
    print(f"improving swaps (any validity): {len(improving)}")
    if improving:
        print(f"  best improving (ign validity): E20={improving[0][0]:.6f} out={improving[0][1]} in={improving[0][2]}")
    # check validity in order, cache per-out Srem/rest
    cache = {}
    nchecked = 0
    first_valid = None
    nvalid = 0
    for e20, o, x in improving:
        if o not in cache:
            rest = [a for a in A if a != o]
            cache[o] = (S - sums_involving(rest, o), rest)
        Srem, rest = cache[o]
        nchecked += 1
        if valid_addition(Srem, rest, x):
            nvalid += 1
            if first_valid is None:
                first_valid = (e20, o, x)
                print(f"  first VALID improving swap: E20={e20:.6f} out={o} in={x} (after checking {nchecked})")
                break
    if first_valid is None:
        print(f"  checked {nchecked} improving swaps: NONE valid -> 1-swap local minimum" if improving
              else "  no improving swaps at all -> 1-swap local minimum")
    sys.stdout.flush()

if __name__ == "__main__":
    main()
