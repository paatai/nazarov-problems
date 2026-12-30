# Curated by Paata Ivanisvili
# Theorem W: |det(f_i(x_j))| <= |lead| |Delta(x)|/prod_{j<k} j! prod_i max_l |x_l-t_i|, real x_l, f_i=P_i e^{i mu_i z}, Wr = lead e^{i sum mu z} prod(z-t_i).
# Lemma J: l! |det(jets at a, row l replaced by values at b)| <= |b-a|^{k-1} Lam^r/r! prod_i max(|a-t_i|,|b-t_i|), r=k-1-l, Lam = max|mu-mean| + sum_i 1/max(|a-t_i|,|b-t_i|) + (k-1)/|b-a|
import numpy as np, sys
from math import factorial
from numpy.polynomial import polynomial as Pl
from wtestk import detpoly
def run(k,seed,N):
    rng=np.random.default_rng(seed); w=0; wj=np.zeros(k); cnt=0
    for it in range(N):
        d=rng.integers(0,4,size=k); mu=np.sort(rng.random(k))*rng.choice([0.5,2,6,20]); sc=rng.choice([.3,1,3])
        if rng.random()<.25: mu=0*mu; d=np.sort(rng.choice(np.arange(7),k,replace=False))
        P=[Pl.polyfromroots(sc*(rng.standard_normal(x)+1j*rng.standard_normal(x)*rng.choice([0,.1,1,3]))) if x else np.array([1.+0j]) for x in d]; D=[[p.astype(complex)] for p in P]
        for j in range(k):
            for r in range(1,k): D[j].append(Pl.polyadd(Pl.polyder(D[j][-1]) if len(D[j][-1])>1 else np.array([0j]),1j*mu[j]*D[j][-1]))
        Np=detpoly([[D[j][r] for j in range(k)] for r in range(k)]); Np=np.trim_zeros(np.where(np.abs(Np)<1e-10*np.abs(Np).max(),0,Np),'b')
        if len(Np)==0: continue
        t=Pl.polyroots(Np) if len(Np)>1 else np.array([]); lead=abs(Np[-1])
        if lead<1e-6*np.abs(Np).max(): continue
        x=np.sort(rng.standard_normal(k)*rng.choice([.2,1,3])); M=np.array([[Pl.polyval(xx,P[j])*np.exp(1j*mu[j]*xx) for j in range(k)] for xx in x]); De=np.prod([x[j]-x[i] for i in range(k) for j in range(i+1,k)])
        B=lead*abs(De)/np.prod([factorial(j) for j in range(k)])*np.prod([np.abs(x-s).max() for s in t]); w=max(w,abs(np.linalg.det(M))/B)
        a,b=x[0],x[-1]; J=np.array([[Pl.polyval(a,D[j][r])*np.exp(1j*mu[j]*a) for j in range(k)] for r in range(k)]); v=np.array([Pl.polyval(b,P[j])*np.exp(1j*mu[j]*b) for j in range(k)]); m=np.maximum(np.abs(a-t),np.abs(b-t)); cnt+=1
        c=(mu.max()+mu.min())/2; Lam=np.abs(mu-c).max()+(1/m).sum()+(k-1)/abs(b-a)
        # jets of e^{-i c z} f: conjugate the space by an exponential (same determinants up to modulus for the centred space)
        J=np.array([[Pl.polyval(a,(lambda l:l)(DD))*np.exp(1j*(mu[j]-c)*a) for j,DD in enumerate(row)] for row in centred(P,mu-c,k)]); v=np.array([Pl.polyval(b,P[j])*np.exp(1j*(mu[j]-c)*b) for j in range(k)])
        for l in range(k):
            JJ=J.copy(); JJ[l]=v; r=k-1-l; wj[l]=max(wj[l],factorial(l)*abs(np.linalg.det(JJ))/(lead*abs(b-a)**(k-1)*Lam**r/factorial(r)*np.prod(m)))
    return cnt,w,wj
def centred(P,mu,k):
    D=[[p.astype(complex)] for p in P]
    for j in range(k):
        for r in range(1,k): D[j].append(Pl.polyadd(Pl.polyder(D[j][-1]) if len(D[j][-1])>1 else np.array([0j]),1j*mu[j]*D[j][-1]))
    return [[D[j][r] for j in range(k)] for r in range(k)]
if __name__=="__main__":
    for k in (2,3,4,5):
        c,w,wj=run(k,int(sys.argv[1]),12000 if k<4 else 4000); print("k=%d: %d cases, Theorem W max ratio %.6f ; Lemma J max ratios l=0..k-1:"%(k,c,w),np.round(wj,5),flush=True)
