# Curated by Paata Ivanisvili
# exploratory: extremal 2D problem for K containing a segment [-bm e, bp e], weight a^2 with a = height above the base line, direction v tilted by om
import numpy as np
from math import *
from scipy.optimize import minimize
xg,wg=np.polynomial.legendre.leggauss(40); xg=(xg+1)/2; wg=wg/2
def tri(P,Q,R,f):
    # integral over triangle of f (degree <=3 polynomial) via Duffy
    A=abs((Q[0]-P[0])*(R[1]-P[1])-(Q[1]-P[1])*(R[0]-P[0]))
    U,V=np.meshgrid(xg,xg,indexing='ij'); W=np.outer(wg,wg)*U
    X=P[0]+U*(Q[0]-P[0])+U*V*(R[0]-Q[0]); Y=P[1]+U*(Q[1]-P[1])+U*V*(R[1]-Q[1])
    return A*np.sum(W*f(X,Y))
def cen(p1,p2,bp,bm,om):
    # region: polygon -bm,bp, arc from angle p1 to p2 (measured from +e): sector pieces from origin
    s0=lambda X,Y:Y**2; sv=lambda X,Y:Y**2*(Y*cos(om)+X*sin(om))
    O=(0.,0.); A=(bp,0.);B=(-bm,0.);a=(cos(p1),sin(p1));b=(cos(p2),sin(p2))
    m=tri(O,A,a,s0)+tri(O,B,b,s0); M=tri(O,A,a,sv)+tri(O,B,b,sv)
    th=p1+(p2-p1)*xg; w=(p2-p1)*wg
    m+=np.sum(w*np.sin(th)**2)/4; M+=np.sum(w*np.sin(th)**2*(np.sin(th)*cos(om)+np.cos(th)*sin(om)))/5
    return M/m
def S(bp,bm,om):
    r=minimize(lambda q:-cen(q[0],q[1],bp,bm,om),[1.04,2.1],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-14,maxiter=2000))
    return -r.fun,r.x
c4,x=S(1,1,0); print('c4',c4,x,'5/4c4',1.25*c4,sin(x[0]),'t0',cos(x[0]))
for b in (.99,.95,.9): print('beta both',b,S(b,b,0)[0]-c4,(S(b,b,0)[0]-c4)/(2*(1-b)),' one side',(S(b,1,0)[0]-c4)/(1-b))
for om in (.01,.05,.1,.2,.4,.8,1.2): print('omega',om,S(1,1,om)[0]-c4,(S(1,1,om)[0]-c4)/om**2)
