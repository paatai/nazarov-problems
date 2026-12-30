# Curated by Paata Ivanisvili
# general k: f_j=P_j e^{i mu_j z}; Wr = e^{i sum mu z} N(z). ratio |det(jets at a, row l replaced by values at -a)| / ( |lead N| (2a)^l/l! prod max(|a-t|,|a+conj t|) )
import numpy as np, sys
from math import factorial
from numpy.polynomial import polynomial as Pl
def detpoly(M):  # determinant of a matrix of polynomials (coefficient arrays, low order first) by expansion
    n=len(M)
    if n==1: return M[0][0]
    out=np.array([0j])
    for j in range(n):
        if np.all(np.abs(M[0][j])==0): continue
        minor=[[M[r][c] for c in range(n) if c!=j] for r in range(1,n)]; out=Pl.polyadd(out,(-1)**j*Pl.polymul(M[0][j],detpoly(minor)))
    return out
def run(k,seed,N):
    rng=np.random.default_rng(seed); worst=np.zeros(k); info=[None]*k; cnt=0
    for it in range(N):
        d=rng.integers(0,4,size=k); mu=np.sort(rng.random(k))*rng.choice([0.5,2,6,20]); sc=rng.choice([.3,1,3]); a=1.0
        if rng.random()<.25: mu=0*mu; d=np.sort(rng.choice(np.arange(7),k,replace=False))
        P=[Pl.polyfromroots(sc*(rng.standard_normal(x)+1j*rng.standard_normal(x)*rng.choice([.1,1,3]))) if x else np.array([1.+0j]) for x in d]
        D=[[p.astype(complex)] for p in P]
        for j in range(k):
            for r in range(1,k): D[j].append(Pl.polyadd(Pl.polyder(D[j][-1]) if len(D[j][-1])>1 else np.array([0j]),1j*mu[j]*D[j][-1]))
        Np=detpoly([[D[j][r] for j in range(k)] for r in range(k)]); Np=np.trim_zeros(np.where(np.abs(Np)<1e-10*np.abs(Np).max(),0,Np),'b')
        if len(Np)==0: continue
        t=Pl.polyroots(Np) if len(Np)>1 else np.array([]); lead=abs(Np[-1])
        if lead<1e-7*np.abs(Np).max(): continue
        J=np.array([[Pl.polyval(a,D[j][r])*np.exp(1j*mu[j]*a) for j in range(k)] for r in range(k)]); v=np.array([Pl.polyval(-a,D[j][0])*np.exp(-1j*mu[j]*a) for j in range(k)])
        B=lead*np.prod(np.maximum(np.abs(a-t),np.abs(a+np.conj(t)))); cnt+=1
        for l in range(k):
            JJ=J.copy(); JJ[l]=v; r=abs(np.linalg.det(JJ))/(B*(2*a)**l/factorial(l))
            if r>worst[l]: worst[l]=r; info[l]=(list(map(int,d)),np.round(mu,2),np.round(t,2))
    return cnt,worst,info
if __name__=="__main__":
    for k in (2,3,4):
        c,w,i=run(k,int(sys.argv[1]),6000 if k<4 else 3000); print("k=%d: %d cases, max ratio for l=0..k-1:"%(k,c),np.round(w,4),"| worst for l=k-1:",i[k-1],flush=True)
