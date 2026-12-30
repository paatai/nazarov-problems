# Curated by Paata Ivanisvili
# LP at a re-entrant vertex: min over pi of max Phi on Gamma\((1-c)hole), hole = {|z-y|<h}, for several c; closed polygon
import numpy as np
from scipy.optimize import linprog
from lp_reent import polygon
def run(V,y,dirs,h,c,q=0.05,sm=0.02,hs=None):
    hs=hs or [h]*len(dirs)
    smin=sm*h; P=polygon(V,y,smin,q); r=np.abs(P-y)
    hole=np.zeros(len(P)); 
    for u,hh in zip(dirs,hs):
        t=(P-y)/u; on=(np.abs(t.imag)<1e-9)&(t.real>=0); hole[on]=np.maximum(hole[on],hh)
    hole[np.abs(P-y)<1e-12]=h
    ends=np.array([y+hh*u for u,hh in zip(dirs,hs)])
    L=np.concatenate([P[r>=hole*(1+1e-9)],ends]); X=P[(r>=(1-c)*hole)&(r>0)]
    sp=np.maximum(smin,q*np.abs(L-y))
    M=np.log(np.maximum(np.abs(X[:,None]-L[None,:]),sp[None,:]/np.e))-np.log(np.abs(X-y))[:,None]
    m,n=M.shape
    res=linprog(np.append(np.zeros(n),1),A_ub=np.hstack([M,-np.ones((m,1))]),b_ub=np.zeros(m),A_eq=[np.append(np.ones(n),0)],b_eq=[1],bounds=[(0,None)]*n+[(None,None)],method='highs')
    return res.fun,res.x[:-1],L,X,M @ res.x[:-1]
if __name__=="__main__":
    Lsh=[0,1,1-1j,-1-1j,-1+1j,1j]
    for h in (0.2,0.05,0.0125):
        for c in (0.0,0.02,0.1,0.2,0.4):
            v,pi,L,X,Ph=run(Lsh,0j,[1,1j],h,c)
            far=pi[np.abs(L)>8*h].sum()
            print('re-entrant vertex h=%.4f c=%.2f: min max Phi=%.3e  (h^2=%.1e) far mass %.2e'%(h,c,v,h*h,far),flush=True)
    for c in (0.0,0.05,0.2):
        v,pi,L,X,Ph=run(Lsh,0j,[1,1j],0.05,c,hs=[0.05,0.2]); print('unequal hole .05,.2 c=',c,'min max Phi=%.3e'%v)
