# Curated by Paata Ivanisvili
# Random test of  theta_j(x) >= E_x theta_j(X_tau), x in S  (canonical functions, N = 2,3; tau = exit time from S).
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from conv_test import build
from theta_test import canon
def harmmat(S, X):
    tot=sum(b-a for a,b in S); dx=tot/160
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
R=float(sys.argv[2]) if len(sys.argv)>2 else 1.8
worst=[]
for tr in range(60):
    M=int(rng.integers(1,4)); N=int(rng.integers(2,4))
    sl=rng.random(M)+.1; sl=sl/sl.sum()*2*R; sg=rng.exponential(.35,size=M-1)*R+.02
    c=rng.random(N)+.1; c=c/c.sum()*R; gg=rng.exponential(.25,size=N-1)*R+.02
    S=build(sl,sg); Sig=build(c,gg)
    g,inS,ii,H=harmmat(S,3*R)
    th,L=canon(S,Sig,g)
    row=[]
    for j in range(N):
        t=np.maximum(th[j],0); h=H @ t[~inS]; d=t[ii]-h
        i1=np.argmax(d); k=np.argmin(d)
        row.append((round(t[ii].max(),2),round(d.min(),2),round(h[k],2)))
    # value at the maximum point of the largest theta
    jm=int(np.argmax([th[j][ii].max() for j in range(N)])); x1=np.argmax(th[jm][ii])
    vals=[(round(max(th[j][ii][x1],0),2),round((H @ np.maximum(th[j],0)[~inS])[x1],2)) for j in range(N)]
    m=min(v[0]-v[1] for v in vals)
    worst.append((m,round(L,2),np.round(sl/R,2).tolist(),np.round(sg/R,2).tolist(),np.round(c/R,2).tolist(),np.round(gg/R,2).tolist(),jm,vals,row))
worst.sort(key=lambda z:z[0])
for w in worst[:10]: print(w)
print("min over all",worst[0][0])
