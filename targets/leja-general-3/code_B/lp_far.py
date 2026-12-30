# Curated by Paata Ivanisvili
# LP: minimise the mass of pi far from y (|z-y| > R0*h) subject to Phi(X) <= 0 on Gamma\((1-c)J0); closed polygon, dense later nodes.
import numpy as np
from scipy.optimize import linprog
from lp_reent import polygon
def run(V,y,dirs,h,c,R0,q=0.05):
    # y a point of Gamma; hole = {|z-y|<h} on the branches through y
    smin=0.02*h; P=polygon(V,y,smin,q); r=np.abs(P-y)
    ends=np.array([y+h*u for u in dirs])
    L=np.concatenate([P[r>=h*(1+1e-9)],ends]); X=P[r>=(1-c)*h]
    sp=np.maximum(smin,q*np.abs(L-y))
    M=np.log(np.maximum(np.abs(X[:,None]-L[None,:]),sp[None,:]/np.e))-np.log(np.abs(X-y))[:,None]
    far=(np.abs(L-y)>R0*h).astype(float)
    res=linprog(far,A_ub=M,b_ub=np.zeros(len(X)),A_eq=[np.ones(len(L))],b_eq=[1],bounds=[(0,None)]*len(L),method='highs')
    if res.status!=0: return None
    pi=res.x; rr=np.abs(L-y); prof=[pi[(rr>=h*4**k*0.999)&(rr<h*4**(k+1)*0.999)].sum() for k in range(9)]
    return res.fun,prof
if __name__=="__main__":
    Lsh=[0,1,1-1j,-1-1j,-1+1j,1j]; Sq=[0,1,1+1j,1j]
    for name,V,y,dirs in (('L-shape re-entrant vertex',Lsh,0j,[1,1j]),('square vertex',Sq,0j,[1,1j]),('L-shape side point d=0.25',Lsh,0.25+0j,[1,-1]),('L-shape side point d=0.05',Lsh,0.05+0j,[1,-1]),('square side point d=.25',Sq,0.25+0j,[1,-1])):
        for h in (0.04,0.02,0.01,0.005):
            if name.startswith('L-shape side point d=0.05') and h>0.045: continue
            r=run(V,y,dirs,h,0.2,8)
            print(name,'h=',h,'infeasible' if r is None else 'far mass %.4e  profile (annuli 4^k h): %s'%(r[0],' '.join('%.1e'%p for p in r[1])),flush=True)
