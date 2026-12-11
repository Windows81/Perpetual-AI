#!/usr/bin/env python3
"""Low-frequency mass E(X)/|A|^4 for B3 sets: can gamma_B3 > 1/7 hold uniformly?

Families: Bose-Chowla (q=17..31), greedy ascending, two-end-cluster greedy,
randomised greedy. For each: verify B3, embed in Z_{2N+v} (v=N^{16/17}),
report E(X)/|A|^4 for X=N^{3/17} and X=10, and |Ahat(r)|/|A| for r=1..6.
Finite calibration only -- not an asymptotic theorem.
"""
import numpy as np, itertools, random, time
from collections import Counter

# ---------- Bose-Chowla over GF(q^3), q prime ----------
def gf_setup(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if all((x**3+a*x*x+b*x+c)%p for x in range(p)):
                    return (a,b,c)
    raise RuntimeError

class GF:
    def __init__(self,p,poly): self.p=p; self.poly=poly
    def mul(self,A,B):
        p=self.p; a,b,c=self.poly; res=[0]*5
        for i in range(3):
            for j in range(3): res[i+j]=(res[i+j]+A[i]*B[j])%p
        for d in (4,3):
            coef=res[d]%p; res[d]=0
            res[d-1]=(res[d-1]-coef*a)%p; res[d-2]=(res[d-2]-coef*b)%p; res[d-3]=(res[d-3]-coef*c)%p
        return tuple(x%p for x in res[:3])
    def pow(self,A,e):
        R=(1,0,0); base=A
        while e:
            if e&1: R=self.mul(R,base)
            base=self.mul(base,base); e>>=1
        return R
    def order(self,A):
        M=self.p**3-1; n=M; fac={}; d=2
        while d*d<=n:
            while n%d==0: fac[d]=fac.get(d,0)+1; n//=d
            d+=1
        if n>1: fac[n]=fac.get(n,0)+1
        o=M
        for q in fac:
            while o%q==0 and self.pow(A,o//q)==(1,0,0): o//=q
        return o

def bose_chowla(q):
    F=GF(q,gf_setup(q)); M=q**3-1; theta=None
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if (a,b,c)!=(0,0,0) and F.order((a,b,c))==M:
                    theta=(a,b,c); break
            if theta: break
        if theta: break
    A=[]; pw=(1,0,0)
    for ex in range(M):
        diff=tuple((x-y)%q for x,y in zip(pw,theta))
        if diff[1]==0 and diff[2]==0: A.append(ex+1)
        pw=F.mul(pw,theta)
    return A

# ---------- greedy B3 ----------
def greedy(candidates):
    A=[]; sums=set()
    for x in candidates:
        new=set()
        for i,a in enumerate(A):
            for b in A[i:]:
                new.add(a+b+x)
            new.add(a+x+x)
        new.add(x+x+x)
        if new.isdisjoint(sums):
            A.append(x); sums|=new
    return A

def verify(A):
    seen=set()
    for s in itertools.combinations_with_replacement(A,3):
        v=sum(s)
        if v in seen: return False
        seen.add(v)
    return True

def report(name,A):
    A=sorted(A); n=len(A); N=max(A)
    ok=verify(A)
    v=max(1,int(round(N**(16/17)))); Mg=2*N+v
    f=np.zeros(Mg); f[np.array(A)-1]=1.0
    Fh=np.fft.fft(f); m4=np.abs(Fh)**4
    def EX(X):
        idx=list(range(1,X+1))+[Mg-r for r in range(1,X+1)]
        return float(np.sum(m4[idx])/n**4)
    X17=max(1,int(round(N**(3/17))))
    r1=[round(float(abs(Fh[r])/n),4) for r in range(1,7)]
    print(f"{name:28s} |A|={n:3d} N={N:6d} n/N^1/3={n/N**(1/3):.3f} B3ok={ok} "
          f"E(X17={X17})/|A|^4={EX(X17):.4f} E(10)/|A|^4={EX(10):.4f} |Ahat(r)|/|A| r=1..6={r1}", flush=True)
    return EX(X17)

t0=time.time()
print("== Bose-Chowla ==")
for q in [17,19,23,29,31]:
    report(f"Bose-Chowla q={q}", bose_chowla(q))
print(f"[{time.time()-t0:.1f}s]")

print("== Greedy ascending, N=30000 ==")
report("greedy", greedy(range(1,30001)))
print(f"[{time.time()-t0:.1f}s]")

print("== Two-end-cluster greedy: candidates [1,3000] U [27001,30000] ==")
report("two-cluster L=3000 N=30000", greedy(list(range(1,3001))+list(range(27001,30001))))
print(f"[{time.time()-t0:.1f}s]")

print("== Randomised greedy, [1,20000], seeds 1..3 ==")
for seed in [1,2,3]:
    cand=list(range(1,20001)); random.Random(seed).shuffle(cand)
    report(f"rand-greedy seed={seed}", greedy(cand))
print(f"[{time.time()-t0:.1f}s] total")

print("== Balanced two-end-cluster greedy (cancellation attempt) ==")
# Interleaved/shuffled orders so both ends get picked (ascending greedy is
# left-heavy). Balanced clusters DO cancel r=1 (|Ahat(1)|/|A| ~ 0.40-0.50)
# but mass moves to r=2,3 (|Ahat(3)|/|A| ~ 0.94-0.96): E/|A|^4 ends up LARGER.
N=30000; L=3000
cand=[]
for d in range(1,L+1): cand += [N+1-d, d]
report("two-cluster interleaved R-first", greedy(cand))
for seed in [1,2,3]:
    cand=list(range(1,L+1))+list(range(N-L+1,N+1)); random.Random(seed).shuffle(cand)
    report(f"two-cluster shuffled seed={seed}", greedy(cand))
print(f"[{time.time()-t0:.1f}s] total")
print("Thm12 universal lower bound: E(X)/|A|^4 >= 1/7 = 0.1429 (asymptotically, suitable X,v)")
