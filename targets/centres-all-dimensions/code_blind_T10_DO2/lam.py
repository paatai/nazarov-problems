# Curated by Paata Ivanisvili
# table of Lambda(bm,bp,om) = sup over H cap wedge regions of (sin om sbar + cos om rbar), weight rho^2
import numpy as np, pickle, sys
from math import *
from multiprocessing import Pool
def moments(p1,p2,bm,bp):
    # region conv(E-,E+,arc[p1,p2]); integrate in "fan" from (0,0): triangles (0,E+,a),(0,b,E-) and sector
    s1,s2,c1,c2=np.sin(p1),np.sin(p2),np.cos(p1),np.cos(p2)
    # triangle with vertices O, (bp,0), (c1,s1): integral of rho^2 = Area/6*(sum yi^2+sum_{i<j} yi yj)= A*s1^2/6 ; A=bp*s1/2
    m=bp*s1**3/12+bm*s2**3/12
    # rho^3: A*s1^3/10 ; sigma*rho^2: A*( ... ) : int x y^2 over triangle = A/30*( sum.. ) formula: E[x y^2] with vertices (0,0),(bp,0),(c1,s1): = s1^2*(2*bp+6*c1)/60 ... use exact: E[l3^2*(bp*l2+c1*l3)] = bp*2!1!/(5!/2!)... 
    # Dirichlet(1,1,1): E[l3^2 l2]=2*1/(3*4*5)=1/30, E[l3^3]=6/(60)=1/10
    r=bp*s1/2*s1**3/10+bm*s2/2*s2**3/10
    s=bp*s1/2*s1**2*(bp/30+c1/10)+bm*s2/2*s2**2*(-bm/30+c2/10)
    # sector: int_0^1 q^3 dq int sin^2 , etc
    F2=lambda t:t/2-np.sin(2*t)/4
    F3=lambda t:-np.cos(t)+np.cos(t)**3/3
    F21=lambda t:np.sin(t)**3/3
    m=m+(F2(p2)-F2(p1))/4; r=r+(F3(p2)-F3(p1))/5; s=s+(F21(p2)-F21(p1))/5
    return m,s,r
def Lam(bm,bp,om,lo=None):
    a,b=sin(om),cos(om)
    c1,c2,w1,w2=pi/2,pi/2,pi/2,pi/2
    best=-9
    for it in range(9):
        P1=np.linspace(max(c1-w1,1e-6),min(c1+w1,pi-1e-6),61); P2=np.linspace(max(c2-w2,1e-6),min(c2+w2,pi-1e-6),61)
        A,B=np.meshgrid(P1,P2,indexing='ij'); m,s,r=moments(A,B,bm,bp); v=np.where((B>=A)&(m>1e-12),(a*s+b*r)/np.maximum(m,1e-300),-9)
        i=np.unravel_index(np.argmax(v),v.shape); best=max(best,v[i]); c1,c2=A[i],B[i]; w1*=.25;w2*=.25
    return best,c1,c2
xs=np.array([0,.02,.05,.1,.2,.3,.4,.55,.7,.85,1.]); oms=np.linspace(-pi/2,pi/2,37)
def f(t): return Lam(1-t[0],1-t[1],t[2])[0]
if __name__=='__main__':
    print(Lam(1,1,0),Lam(.5,1,0)[0],Lam(.5,1,.3)[0],Lam(.5,1,-.3)[0],Lam(.5,1,1.5)[0],Lam(1,1,pi/2)[0])
    with Pool(8) as p: T=np.array(p.map(f,[(x,y,o) for x in xs for y in xs for o in oms],chunksize=50)).reshape(len(xs),len(xs),len(oms))
    pickle.dump((xs,oms,T),open('lamtab.pkl','wb')); c=0.6896416352122605
    for x,y in ((0,0),(.05,0),(.2,0),(.4,0),(.2,.2)): i=list(xs).index(x);j=list(xs).index(y); print(x,y,np.round(T[i,j]-c,4)[::3])
