#!/usr/bin/env python3
"""Randomised 2-swap search on a B3 set: remove two elements, re-add two,
keep any result that is B3 and has lower E20.  Measurement only.

Usage: bc_2swap.py <setfile> [N] [trials]
"""
import itertools, math, random, sys

def load(path):
    return [int(x) for x in open(path).read().split()]

def sums_involving(rest, o):
    out = [3*o]
    for a in rest:
        out.append(2*o + a)
    for a, b in itertools.combinations_with_replacement(rest, 2):
        out.append(o + a + b)
    return out

def add_ok(rest, S, x):
    ns = sums_involving(rest, x)
    if len(set(ns)) != len(ns):
        return False
    if any(t in S for t in ns):
        return False
    return True

def main():
    path = sys.argv[1]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else None
    trials = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    A = load(path)
    k = len(A)
    N = N if N is not None else max(A)
    v = round(N ** (16 / 17)); Mg = 2 * N + v

    ph = {}
    for x in range(1, N + 1):
        ph[x] = [math.cos(2*math.pi*rr*x/Mg) + 1j*math.sin(2*math.pi*rr*x/Mg)
                  for rr in range(1, 21)]

    def E(A):
        s = sum(abs(sum(ph[a][rr-1] for a in A))**4 for rr in range(1, 21))
        return 2 * s / k**4

    def triple_sums(A):
        return set(sum(c) for c in itertools.combinations_with_replacement(A, 3))

    cur = E(A)
    best = cur
    rng = random.Random(1)
    found = 0
    for it in range(trials):
        o1, o2 = rng.sample(A, 2)
        rest = [a for a in A if a != o1 and a != o2]
        # S = triple sums of rest
        S = triple_sums(rest)
        # valid first additions
        xs = [x for x in range(1, N+1) if x not in A and add_ok(rest, S, x)]
        if not xs:
            continue
        # for each x, valid second additions y
        pairs = []
        for x in xs:
            Sx = set(S)
            for t in sums_involving(rest + [x], x):
                Sx.add(t)
            ys = [y for y in range(1, N+1) if y not in A and y != x and add_ok(rest + [x], Sx, y)]
            for y in ys:
                A2 = sorted(rest + [x, y])
                if len(triple_sums(A2)) != len(A2)*(len(A2)+1)*(len(A2)+2)//6:
                    continue
                e2 = E(A2)
                if e2 < cur - 1e-9:
                    found += 1
                    print(f"trial {it}: valid improving 2-swap: E {cur:.6f} -> {e2:.6f} out={o1},{o2} in={x},{y}")
                    cur = e2
                    if e2 < best:
                        best = e2
                    break
            if found:
                break
    print(f"done: valid improving 2-swaps: {found}; best E20={best:.6f} (start {E(A):.6f})")

if __name__ == "__main__":
    main()
