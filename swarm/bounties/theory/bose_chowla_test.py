import numpy as np, itertools
from collections import Counter

def gf_setup(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                ok=True
                for x in range(p):
                    if (x**3 + a*x*x + b*x + c) % p == 0:
                        ok=False; break
                if ok:
                    return (a,b,c)
    raise RuntimeError

class GF:
    def __init__(self,p,poly):
        self.p=p; self.poly=poly
    def mul(self,A,B):
        p=self.p; a,b,c=self.poly
        res=[0]*5
        for i in range(3):
            for j in range(3):
                res[i+j]=(res[i+j]+A[i]*B[j])%p
        for d in (4,3):
            coef=res[d]%p
            res[d]=0
            res[d-1]=(res[d-1]-coef*a)%p
            res[d-2]=(res[d-2]-coef*b)%p
            res[d-3]=(res[d-3]-coef*c)%p
        return tuple(x%p for x in res[:3])
    def pow(self,A,e):
        R=(1,0,0); base=A
        while e:
            if e&1: R=self.mul(R,base)
            base=self.mul(base,base); e>>=1
        return R
    def sub(self,A,B): return tuple((x-y)%self.p for x,y in zip(A,B))
    def order(self,A):
        M=self.p**3-1
        n=M; fac={}
        d=2
        while d*d<=n:
            while n%d==0: fac[d]=fac.get(d,0)+1; n//=d
            d+=1
        if n>1: fac[n]=fac.get(n,0)+1
        ord=M
        for q in fac:
            while ord%q==0 and self.pow(A,ord//q)==(1,0,0): ord//=q
        return ord

def bose_chowla(p):
    poly=gf_setup(p)
    F=GF(p,poly)
    M=p**3-1
    theta=None
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (a,b,c)==(0,0,0): continue
                if F.order((a,b,c))==M:
                    theta=(a,b,c); break
            if theta: break
        if theta: break
    assert theta, "no generator"
    A=[]
    powt=(1,0,0)
    for aex in range(M):
        diff=F.sub(powt,theta)
        if diff[1]==0 and diff[2]==0:
            A.append(aex)
        powt=F.mul(powt,theta)
    return A, theta, poly

def analyze(p):
    A0,theta,poly=bose_chowla(p)
    M=p**3-1
    A=sorted(a+1 for a in A0)
    n=len(A); N=max(A)
    print(f"\np={p} poly={poly} theta={theta} |A|={n} N={N} n/N^(1/3)={n/N**(1/3):.4f}")
    print(" A=",A)
    sums={}
    ok=True
    for s in itertools.combinations_with_replacement(A,3):
        v=sum(s)
        if v in sums: ok=False; print(" collision",s,sums[v]); break
        sums[v]=s
    print(" B3 verified:", ok, "distinct sums:", len(sums))
    Aset=set(A)
    T=Counter()
    for a1 in A:
        for a2 in A:
            s=a1+a2
            for b in A:
                T[s-b]+=1
    maxratio=0; arg=None
    for y,c in T.items():
        denom=(1+n*(1 if y in Aset else 0))
        ratio=c/denom
        if ratio>maxratio: maxratio=ratio; arg=(y,c,denom)
    print(f" triple: max T(y)/(1+|A|1_A(y)) = {maxratio:.4f} at y={arg}   (Lemma16 proof claims <=2)")
    AA=Counter()
    for a1 in A:
        for a2 in A: AA[a1-a2]+=1
    Q=Counter()
    for a1 in A:
        for a2 in A:
            for b1 in A:
                s=a1+a2-b1
                for b2 in A:
                    Q[s-b2]+=1
    maxratio=0; arg=None
    for x,c in Q.items():
        denom=2*n*(1+AA.get(x,0))
        ratio=c/denom
        if ratio>maxratio: maxratio=ratio; arg=(x,c,AA.get(x,0))
    print(f" quadruple: max Q(x)/(2|A|(1+(A*A)(x))) = {maxratio:.4f} at x={arg}")
    v=max(1,int(N**(16/17))); X=max(1,int(N**(3/17)))
    Mgroup=2*N+v
    f=np.zeros(Mgroup); f[np.array(A)-1]=1.0
    Fhat=np.fft.fft(f)
    mag4=np.abs(Fhat)**4
    idx=[r for r in range(1,X+1)]+[Mgroup-r for r in range(1,X+1)]
    EX=np.sum(mag4[idx])
    print(f" Fourier Z_{Mgroup}: E(X={X})/|A|^4={EX/n**4:.4f}  (Thm12: >=1/7)")
    print("  |Ahat(r)|/|A| r=1..5:", [round(float(abs(Fhat[r])/n),4) for r in range(1,6)])

for p in [5,7,11,13]:
    analyze(p)
