# Curated by Paata Ivanisvili
# Is  t_j(x) = (1/2) log (K_j(x,x)/sigma_j)  >=  E_x t_j(X_tau)  EXACTLY for x in S?   (N = 1,2,3; small areas)
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from conv_test import build
from theta_test import canon
def harmmat(S, X, nd):
    tot=sum(b-a for a,b in S); dx=tot/nd
    lo=S[0][0]-X; hi=S[-1][1]+X
    g=np.arange(lo,hi,dx)+dx/2
    inS=np.zeros(len(g),bool)
    for a,b in S: inS|=(g>a)&(g<b)
    ii=np.where(inS)[0]
    k=np.rint(np.abs(g[ii][:,None]-g[None,:])/dx)
    W=np.where(k>0,(1/(np.maximum(k,1)-.5)-1/(k+.5))/dx,0)
    M=np.diag(np.full(len(ii),4/dx))-W[:,ii]
    return g,inS,ii,np.linalg.solve(M,W[:,~inS])
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
out=[]
for tr in range(60):
    a=[.3,.7,1.2,2.,3.][tr%5]
    M=int(rng.integers(1,4)); N=int(rng.integers(1,4))
    sl=rng.random(M)+.1; sl=sl/sl.sum(); sg=rng.exponential(.5,size=M-1)+.03
    c=rng.random(N)+.1; c=c/c.sum()*a; gg=rng.exponential(.5,size=N-1)*a+.03
    S=build(sl,sg); Sig=build(c,gg)
    g,inS,ii,H=harmmat(S,12.,120)
    th,L=canon(S,Sig,g)
    for j in range(N):
        t=th[j]-.5*np.log(c[j]); d=t[ii]-H @ t[~inS]; k=np.argmin(d)
        out.append((d[k],a,j,round(t[ii].max(),4),round(t.min(),5),np.round(sl,2).tolist(),np.round(sg,2).tolist(),np.round(c,2).tolist(),np.round(gg,2).tolist()))
out.sort(key=lambda r:r[0])
for r in out[:10]: print(r)
print("number negative (< -1e-3):",sum(r[0]<-1e-3 for r in out),"of",len(out))
