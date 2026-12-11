#!/usr/bin/env python3
"""Independent verification + arbitrary-set convex floors for b3_anneal_results.txt.

1. Parse each SET from b3_anneal_results.txt, verify B3 by brute force, recompute
   E_X/|A|^4 by FFT in (a) the annealer's fixed embedding (N0=30000, v=N0^{16/17})
   and (b) the section-16 protocol (N=max A).
2. Convex floor: min over probability measures mu on angles [0,theta_max] of
   sum_{r=1..X} 2|m_r(mu)|^4,  m_r = int e^{ir theta} dmu.
   Grid 181 points + SLSQP analytic gradient, 3 starts. Finite calibration only.
"""
import numpy as np, itertools, re
from scipy.optimize import minimize

def verify(A):
    seen=set()
    for s in itertools.combinations_with_replacement(A,3):
        v=sum(s)
        if v in seen: return False
        seen.add(v)
    return True

def E_fft(A, N, Mg):
    n=len(A); f=np.zeros(Mg)
    for a in A: f[a-1]+=1
    Fh=np.fft.fft(f); m4=np.abs(Fh)**4
    out={}
    for X in [6,10,17,20]:
        idx=list(range(1,X+1))+[Mg-r for r in range(1,X+1)]
        out[X]=float(np.sum(m4[idx])/n**4)
    return out

print("== Verify annealer sets ==")
txt=open("swarm/bounties/theory/b3_anneal_results.txt").read()
blocks=txt.split("===")
for b in blocks:
    m=re.search(r"SET((?:\s+\d+)+)", b)
    if not m: continue
    hdr=b.strip().splitlines()[0] if b.strip() else "?"
    A=[int(x) for x in m.group(1).split()]
    ok=verify(A)
    e_fixed=E_fft(A,30000,76359)
    Nmax=max(A); v=max(1,int(round(Nmax**(16/17)))); e_proto=E_fft(A,Nmax,2*Nmax+v)
    print(f"{hdr} |A|={len(A)} B3={ok} fixedN0: E6={e_fixed[6]:.4f} E10={e_fixed[10]:.4f} "
          f"E17={e_fixed[17]:.4f} E20={e_fixed[20]:.4f} | proto(N=maxA={Nmax}): "
          f"E6={e_proto[6]:.4f} E10={e_proto[10]:.4f} E17={e_proto[17]:.4f} E20={e_proto[20]:.4f}", flush=True)

def min_measure(theta_max, X, G=181, seed=1):
    th=np.linspace(0,theta_max,G)
    E=np.exp(1j*np.outer(th,np.arange(1,X+1)))
    def obj(w):
        mm=w@E; return 2*np.sum(np.abs(mm)**4)
    def jac(w):
        mm=w@E; return 8*np.real(E@(np.abs(mm)**2*np.conj(mm)))
    cons={'type':'eq','fun':lambda w: np.sum(w)-1,'jac':lambda w: np.ones_like(w)}
    rng=np.random.default_rng(seed)
    starts=[np.ones(G)/G]
    for _ in range(2):
        w=rng.random(G); starts.append(w/w.sum())
    best=None
    for w0 in starts:
        r=minimize(obj,w0,jac=jac,bounds=[(0,1)]*G,constraints=cons,method='SLSQP',
                   options={'maxiter':600,'ftol':1e-13})
        if best is None or r.fun<best.fun: best=r
    mm=best.x@E
    print(f"theta_max={theta_max:.4f} X={X:2d} convex-min={best.fun:.6f} |m1|={abs(mm[0]):.4f} |m2|={abs(mm[1]) if X>=2 else 0:.4f}", flush=True)
    return best.fun

print("\n== Convex floors, finite embedding N=30000 (theta_max=2.4685) ==")
tmax=2*np.pi*30000/76359
for X in [6,10,17,20]:
    min_measure(tmax,X)
print("\n== Convex floors, asymptotic embedding (theta_max=pi) ==")
for X in [6,10,17,20]:
    min_measure(np.pi,X)
print("\nDone.")
