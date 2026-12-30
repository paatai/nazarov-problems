# Curated by Paata Ivanisvili
# N096, hostile audit: simulation of the four-arm probability of the random plane wave under the Palm law of a zero saddle (sanity check of Theorem 1, no proof).
# Conditioned on F(0)=0, grad F(0)=0:  F = sqrt2 sum_{k>=2} J_k(r)(a_k cos k phi + b_k sin k phi), weight |det Hessian| ~ a_2^2+b_2^2 (then rotate to b_2=0).
# Sectors are followed ring by ring on a triangulated polar grid (union-find); for each sample: first radius at which two sectors of the same sign are joined.
import numpy as np, sys
from scipy.special import jv
from numba import njit
@njit(cache=True)
def first_join(S):                  # S[j,i] sign (bool) on ring j, angle i; returns the first ring at which 2 of the 4 sectors are joined, -1 if never, -2 if the first ring has not 4 sectors
    J,N=S.shape; par=np.arange(J*N)
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    ch=0; st=np.zeros(4,np.int64)
    for i in range(N):
        if S[0,i]!=S[0,i-1]:
            if ch<4: st[ch]=i
            ch+=1
    if ch!=4: return -2
    for i in range(N):
        if S[0,i]==S[0,i-1]:
            a=f(i); b=f((i-1)%N)
            if a!=b: par[a]=b
    for j in range(1,J):
        for i in range(N):
            x=j*N+i
            for (jj,ii) in ((j,(i-1)%N),(j-1,i),(j-1,(i-1)%N)):
                if S[jj,ii]==S[j,i]:
                    a=f(x); b=f(jj*N+ii)
                    if a!=b: par[a]=b
        if f(st[0])==f(st[2]) or f(st[1])==f(st[3]): return j
    return -1
Rmax=float(sys.argv[1]); n=int(sys.argv[2]); seed=int(sys.argv[3]); rng=np.random.default_rng(seed)
r=np.concatenate([np.geomspace(.01,.5,40)[:-1],np.arange(.5,Rmax+.2,.2)]); K=int(Rmax+12*Rmax**(1/3)+12); N=2**int(np.ceil(np.log2(2*np.pi*Rmax/.2))); k=np.arange(K+1); JJ=jv(k[None,:],r[:,None])
out=[]
for _ in range(n):
    c=(rng.normal(size=K+1)-1j*rng.normal(size=K+1)); c[:2]=0; c[2]=np.sqrt(rng.chisquare(4)); spec=np.zeros((len(r),N//2+1),complex); spec[:,:K+1]=JJ*c*N/2; F=np.fft.irfft(spec,N,axis=1); out.append(first_join(F>0))
out=np.array(out); bad=(out==-2).sum(); out=out[out!=-2]; rad=np.where(out==-1,np.inf,r[np.clip(out,0,None)])
np.save(sys.argv[4],rad); print(seed,len(rad),bad)
