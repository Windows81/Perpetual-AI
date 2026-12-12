#!/usr/bin/env python3
"""Enumerate the Bose-Chowla family over all primitive elements theta.

For fixed GF(q^3) (from b3_dense_gen) with base primitive g0 and a discrete
log table, the BC set for primitive theta is
    A_theta = { log_{g0}(theta+beta)+1 : beta in F_q, theta+beta != 0 }.
(Original construction: a in A iff theta^a - theta in F_q, shifted by +1.)
We compute E_X/|A|^4 (embedding Z_{2N+v}, N=q^3) for every primitive theta
and report the distribution and minimum.  Minima are re-verified B3 by brute
force.  Measurement only; nothing here is a bound.
"""
import itertools, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b3_dense_gen import GF, gf_setup, verify_b3

def find_generator(F):
    p = F.p; M = p**3 - 1
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (a, b, c) == (0, 0, 0):
                    continue
                if F.order((a, b, c)) == M:
                    return (a, b, c)
    raise RuntimeError("no generator")

def enc(p, t):
    return t[0] + p * t[1] + p * p * t[2]

def E_vals(A, N):
    A = np.asarray(A, dtype=float)
    v = round(N ** (16 / 17)); Mg = 2 * N + v
    r = np.arange(1, 21)
    ph = 2 * np.pi * np.outer(r, A) / Mg
    hats = (np.cos(ph).sum(axis=1) ** 2 + np.sin(ph).sum(axis=1) ** 2) / len(A) ** 2
    cum = 2 * np.cumsum(hats ** 2)
    return {X: float(cum[X - 1]) for X in (6, 10, 17, 20)}

def search(q):
    poly = gf_setup(q)
    F = GF(q, poly)
    M = q**3 - 1
    N = q**3
    g0 = find_generator(F)
    # discrete log table base g0 and power table
    dlog = {}
    powers = []
    cur = (1, 0, 0)
    for e in range(M):
        dlog[enc(q, cur)] = e
        powers.append(cur)
        cur = F.mul(cur, g0)
    results = []  # (E20, E17, t, A)
    ts = [t for t in range(M) if math.gcd(t, M) == 1]
    for t in ts:
        theta = powers[t]
        A = []
        for beta in range(q):
            elt = ((theta[0] + beta) % q, theta[1], theta[2])
            if elt == (0, 0, 0):
                continue
            A.append(dlog[enc(q, elt)] + 1)
        A = sorted(A)
        if len(A) != q:
            continue
        E = E_vals(A, N)
        results.append((E[20], E[17], t, theta, A))
    results.sort(key=lambda z: z[0])
    Es = np.array([r[0] for r in results])
    print(f"q={q} poly={poly} g0={g0} #primitive={len(results)}")
    print(f"  E20 min={Es.min():.4f} p5={np.percentile(Es,5):.4f} "
          f"median={np.percentile(Es,50):.4f} p95={np.percentile(Es,95):.4f} max={Es.max():.4f}")
    for rank in (0, 1, 2):
        e20, e17, t, theta, A = results[rank]
        E = E_vals(A, N)
        ok = verify_b3(A)
        print(f"  rank{rank}: t={t} theta={theta} E6={E[6]:.4f} E10={E[10]:.4f} "
              f"E17={E[17]:.4f} E20={E[20]:.4f} B3={ok}")
    return results

def main():
    qs = [int(x) for x in sys.argv[1:]] or [31]
    here = os.path.dirname(os.path.abspath(__file__))
    for q in qs:
        res = search(q)
        e20, e17, t, theta, A = res[0]
        path = os.path.join(here, f"bc_family_best_q{q}.txt")
        with open(path, "w") as f:
            f.write(" ".join(str(a) for a in A) + "\n")
        print(f"  wrote best set -> {path}")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
