# Curated by Paata Ivanisvili
# LP: closed polygon Gamma, y on a side near a re-entrant vertex, gap J0=(y-a,y+b) without later nodes, later nodes dense elsewhere.
# find probability pi on L = Gamma\J0 minimising max over X in Gamma\((1-c)J0) of Phi(X) = int log|X-z| dpi - log|X-y|
import numpy as np, sys
from scipy.optimize import linprog
def polygon(V,y,smin,q):
    # graded points on polygon: geometric refinement towards y
    pts=[]
    V=np.array(V); n=len(V)
    for i in range(n):
        A,B=V[i],V[(i+1)%n]; Ln=abs(B-A)
        t=0.0; pts.append(A)
        while True:
            p=A+(B-A)/Ln*t; h=max(smin,q*abs(p-y)); 
            t+=h
            if t>=Ln: break
            pts.append(A+(B-A)/Ln*t)
    return np.array(pts)
def run(V,vert,dirn,d,a,b,c,q=0.05):
    y=vert+d*dirn; smin=0.02*min(a,b)
    P=polygon(V,y,smin,q)
    u=(P-y)/dirn; on=np.abs(u.imag)<1e-9
    inJ=on&(u.real>-a+1e-12)&(u.real<b-1e-12)
    inJc=on&(u.real>-(1-c)*a)&(u.real<(1-c)*b)
    L=np.concatenate([P[~inJ],[y-a*dirn,y+b*dirn]])
    X=P[~inJc]
    # avoid log 0: use half-shifted regularisation: distance floor = local spacing/ e
    sp=np.maximum(smin,q*np.abs(L-y))
    M=np.log(np.maximum(np.abs(X[:,None]-L[None,:]),sp[None,:]/np.e))-np.log(np.abs(X-y))[:,None]
    m,n=M.shape
    A=np.hstack([M,-np.ones((m,1))]); res=linprog(np.append(np.zeros(n),1),A_ub=A,b_ub=np.zeros(m),A_eq=[np.append(np.ones(n),0)],b_eq=[1],bounds=[(0,None)]*n+[(None,None)],method='highs')
    return res.fun,m,n
if __name__=="__main__":
    s=1j
    # L-shape with re-entrant vertex at 0 (exterior angle pi/2): vertices ccw
    Lsh=[0,1,1-1j,-1-1j,-1+1j,1j]
    for d in (0.2,0.05,0.0125,0.003):
        for f in (0.1,0.5,0.9):
            v,m,n=run(Lsh,0,1.0+0j,d,f*d,f*d,0.2)
            print('L-shape d=%.4f a=b=%.2f d: min max Phi = %.3e  /(mu-scale f d^2=%.1e)'%(d,f,v,f*d*d),m,n,flush=True)
