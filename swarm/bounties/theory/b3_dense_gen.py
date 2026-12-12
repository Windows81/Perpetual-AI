#!/usr/bin/env python3
"""Bose-Chowla B3 seed sets at prime density q=31,37,47 (k=q, N=q^3)."""
import itertools, math, os, sys

def gf_setup(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                ok = True
                for x in range(p):
                    if (x**3 + a*x*x + b*x + c) % p == 0:
                        ok = False; break
                if ok:
                    return (a, b, c)
    raise RuntimeError("no irreducible poly")

class GF:
    def __init__(self, p, poly):
        self.p = p; self.poly = poly
    def mul(self, A, B):
        p = self.p; a, b, c = self.poly
        res = [0]*5
        for i in range(3):
            for j in range(3):
                res[i+j] = (res[i+j] + A[i]*B[j]) % p
        for d in (4, 3):
            coef = res[d] % p
            res[d] = 0
            res[d-1] = (res[d-1]-coef*a) % p
            res[d-2] = (res[d-2]-coef*b) % p
            res[d-3] = (res[d-3]-coef*c) % p
        return tuple(x % p for x in res[:3])
    def pow(self, A, e):
        R = (1, 0, 0); base = A
        while e:
            if e & 1: R = self.mul(R, base)
            base = self.mul(base, base); e >>= 1
        return R
    def sub(self, A, B): return tuple((x-y) % self.p for x, y in zip(A, B))
    def order(self, A):
        M = self.p**3 - 1
        n = M; fac = {}
        d = 2
        while d*d <= n:
            while n % d == 0: fac[d] = fac.get(d, 0)+1; n //= d
            d += 1
        if n > 1: fac[n] = fac.get(n, 0)+1
        ordv = M
        for q in fac:
            while ordv % q == 0 and self.pow(A, ordv//q) == (1, 0, 0): ordv //= q
        return ordv

def bose_chowla(p):
    poly = gf_setup(p)
    F = GF(p, poly)
    M = p**3 - 1
    theta = None
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (a, b, c) == (0, 0, 0): continue
                if F.order((a, b, c)) == M:
                    theta = (a, b, c); break
            if theta: break
        if theta: break
    assert theta, "no generator"
    A = []
    powt = (1, 0, 0)
    for aex in range(M):
        diff = F.sub(powt, theta)
        if diff[1] == 0 and diff[2] == 0:
            A.append(aex + 1)
        powt = F.mul(powt, theta)
    return sorted(A), theta, poly

def verify_b3(A):
    seen = set()
    for s in itertools.combinations_with_replacement(A, 3):
        v = sum(s)
        if v in seen: return False
        seen.add(v)
    return True

def E_direct(A, N, Xmax=20):
    n = len(A)
    v = round(N**(16/17)); Mg = 2*N + v
    hats = []
    for r in range(1, Xmax+1):
        sre = sum(math.cos(2*math.pi*r*a/Mg) for a in A)
        sim = sum(math.sin(2*math.pi*r*a/Mg) for a in A)
        hats.append((sre*sre + sim*sim)/n**2)
    out = {}
    s = 0.0
    for r in range(1, Xmax+1):
        s += 2*hats[r-1]**2
        out[r] = s
    return out, hats, Mg, v

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    for q in [31, 37, 47]:
        A, theta, poly = bose_chowla(q)
        N = q**3
        ok = verify_b3(A)
        E, hats, Mg, v = E_direct(A, N)
        path = os.path.join(here, f"bc_seed_q{q}.txt")
        with open(path, "w") as f:
            f.write(" ".join(str(a) for a in A) + "\n")
        print(f"q={q} |A|={len(A)} N={N} B3={ok} E6={E[6]:.4f} E10={E[10]:.4f} E17={E[17]:.4f} E20={E[20]:.4f}")
        sys.stdout.flush()

if __name__ == "__main__":
    main()