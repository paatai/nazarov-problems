# Curated by Paata Ivanisvili
# s=14 (or 13): in each plane 32 orthants with sign vectors +-rows of a Hadamard matrix of order 16 (16-s columns deleted): the matrix I is then a multiple of 1.
# extra interaction of orthants at Hamming distance h; density F(counts) from count2.py
import sys, numpy as np
from count2 import *
from scipy.linalg import hadamard
s=int(sys.argv[1]); edges=[float(v) for v in sys.argv[2].split(',')]+[np.inf]; F=np.load('F_s%d.npy'%s); nq=8
r=len(edges)-1; lev=[allstates(k,r) for k in range(s+1)]; ids=[{n:i for i,n in enumerate(L)} for L in lev]
nx=[np.array([[ids[k+1][tuple(n[c]+(c==a) for c in range(r))] for a in range(r)] for n in lev[k]]) for k in range(s)]
Hm=hadamard(16)[:,1:s+1] if s<=15 else None; C=np.concatenate([Hm,-Hm]); print('sum of outer products off-diagonal max',np.abs((C.T @ C)-32*np.eye(s)).max())
D=np.array([[int((u!=v).sum()) for v in C] for u in C]); hs,cnt=np.unique(D[0],return_counts=True); print('distances',dict(zip(hs.tolist(),cnt.tolist())), 'same for all words:',all((np.sort(D[i])==np.sort(D[0])).all() for i in range(32)))
S=Setup(s,edges,nq=nq); e=S.e0 @ F; V,W=Vnodes(nq); N=len(F)
QF={int(h):0.0 for h in hs}
for v,w in zip(V,W):
    T,Dm=mats(edges,v)
    for h in QF:
        # value of sum_{n,n'} F F' [ (s-h) D+ T+^{s-h-1} T-^h + h D- T-^{h-1} T+^{s-h} ]; propagate F-contracted from the end is not possible with counts -> full DP
        A=np.ones((1,1)); k=0
        seq=[0]*(s-h)+[1]*h
        if h<s:
            A=np.ones((1,1))
            for k,sg in enumerate([0]*(s-h-1)+[1]*h): A=step(A,nx[k],len(lev[k+1]),T[sg])
            QF[h]+=2*w*(s-h)*(F @ step(A,nx[s-1],N,Dm[0]) @ F)
        if h>0:
            if T[1].max()**h<1e-14: continue
            A=np.ones((1,1))
            for k,sg in enumerate([0]*(s-h)+[1]*(h-1)): A=step(A,nx[k],len(lev[k+1]),T[sg])
            QF[h]+=2*w*h*(F @ step(A,nx[s-1],N,Dm[1]) @ F)
p=32*e; M=1/p; own=-sum(c*QF[int(h)] for h,c in zip(hs,cnt))/e; oth=(1-p)*(F @ S.C @ F)/e**2
print('s=%d per distance: '%s,{h:round(-QF[h]/e,6) for h in QF}); print('32 orthants per plane: M=1/p=%.1f planes, d=%.0f, own=%.5f other=%.5f trace/c=%.5f'%(M,s*M,own,oth,own+oth))
