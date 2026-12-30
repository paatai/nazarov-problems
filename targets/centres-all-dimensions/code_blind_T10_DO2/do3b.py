# Curated by Paata Ivanisvili
# exploratory: S(h,w,om) = sup <g,v> over K in B^4 containing the chord p,q ; cylindrical coordinates about the chord
import numpy as np
from math import *
from scipy.optimize import minimize
xg,wg=np.polynomial.legendre.leggauss(30); xg=(xg+1)/2; wg=wg/2
UU,VV=np.meshgrid(xg,xg,indexing='ij'); WW=np.outer(wg,wg)*UU
def tri(P,Q,R,f):
    A=abs((Q[0]-P[0])*(R[1]-P[1])-(Q[1]-P[1])*(R[0]-P[0]))
    X=P[0]+UU*(Q[0]-P[0])+UU*VV*(R[0]-Q[0]); Y=P[1]+UU*(Q[1]-P[1])+UU*VV*(R[1]-Q[1])
    return A*np.sum(WW*f(X,Y))
def J(l,kap,al,be,a,b):
    # half plane coords (t,rho); circle centre (0,-kap), radius r=sqrt(l^2+kap^2); arc angles a<b ; functional al+..: returns mass and moments of t and rho
    r=sqrt(l*l+kap*kap); C=(0.,-kap)
    pa=(r*cos(a),r*sin(a)-kap); pb=(r*cos(b),r*sin(b)-kap)
    # region = triangle fan from (0,0): (l,0)-pa, pa..pb arc, pb-(-l,0)
    out=[]
    fs=[lambda X,Y:Y**2,lambda X,Y:Y**2*X,lambda X,Y:Y**3]
    th=a+(b-a)*xg
    for f in fs:
        v=tri((0.,0.),(l,0.),pa,f)+tri((0.,0.),pb,(-l,0.),f)
        # sector-like part: triangle (0,0), pa, pb plus circular segment: integrate along rays from (0,0) to arc points
        # param: arc point y(th), area element for x=q*y: q dq * (y x y') dth
        yx=r*np.cos(th); yy=r*np.sin(th)-kap; dyx=-r*np.sin(th); dyy=r*np.cos(th); cr=yx*dyy-yy*dyx
        Q=xg[:,None]; v+=np.sum(wg[:,None]*Q*f(Q*yx[None,:],Q*yy[None,:])*(cr*wg*(b-a))[None,:])
        out.append(v)
    return out
def cen(h,w,om,psi,a,b):
    # n = h v' + w what, v = cos(om) v' + sin(om) f, u = cos(psi) v' + sin(psi) what (what the unit vector of w)
    n2=h*h+w*w; l=sqrt(1-n2); kap=h*cos(psi)+w*sin(psi)
    m,mt,mr=J(l,kap,0,0,a,b)
    return h*cos(om)+sin(om)*mt/m+cos(om)*cos(psi)*mr/m
def S(h,w,om):
    best=None
    for st in ([0.,1.04,2.1],[-0.3,1.0,2.0]):
        def f(q):
            if not(0.05<q[1]<q[2]-1e-6<3.1): return 1.0
            return -cen(h,w,om,*q)
        r=minimize(f,st,method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=2000))
        if best is None or r.fun<best.fun: best=r
    return -best.fun,best.x
if __name__=='__main__':
    c4=S(0,0,0)[0]; print('c4',c4)
    for h in (.02,-.02,.05,-.05,-.1,-.2): v=S(h,0,0)[0]-c4; print('h',h,v,v/h)
    for w in (.02,.05,.1,.2,.3,.5): v,x=S(0,w,0); print('w',w,v-c4,(v-c4)/w**2,'psi',x[0])
    for om in (.05,.1): v=S(0,0,om)[0]-c4; print('om',om,v/om**2)
    for h,w,om in ((0,.1,.1),(.05,.1,0),(.05,0,.1),(-.05,.1,0)): print(h,w,om,S(h,w,om)[0]-c4)
