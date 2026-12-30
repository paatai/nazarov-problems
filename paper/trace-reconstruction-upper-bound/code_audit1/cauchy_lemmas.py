# Curated by Paata Ivanisvili
# N203, paper audit 1: Lemma 3.1 (inequality and mass) and Lemma 3.2 (what the best adversary (g,h) can reach).
import numpy as np
from scipy.optimize import linprog, minimize_scalar
rho=lambda v:1/(np.pi*(1+v*v))
def m(v,r,J=20000):
    j=np.arange(J); s=(-1.0)**j; w=np.ones(J); w[-1]=.5
    return np.where(v>=r/2,[(s*w*rho(a+j*r)).sum() for a in v],[(s*w*rho(a-(j+1)*r)).sum() for a in v])
for r in (.05,.5,1,2.12,5,30):
    v=np.concatenate([np.linspace(-3*r,3*r,601),np.random.default_rng(1).uniform(-20,20,200)]); a=m(v,r); b=m(v+r,r)
    g=np.tan(np.linspace(-np.pi/2,np.pi/2,8001)[1:-1]); M=2*np.trapezoid(m(g,r,4000),g)
    print('Lemma 3.1 r=%5.2f: min m=%.1e, max(m(v)+m(v+r)-rho)=%.1e, 2*mass=%.5f formula %.5f'%(r,a.min(),(a+b-rho(v)).max(),M,1-4/np.pi*np.arctan(np.exp(-np.pi/r))))
# Lemma 3.2(ii): adversary. For given theta and R (G=0.355R) minimize int(g+h) subject to: on J either g>c (h=0) or h>=2c-R-max(g,R).
# For fixed R the pointwise cost of h is H(g)=2c-R-max(g,R) for g<=c and 0 for g>c; its lower convex envelope gives the relaxed (true) minimum.
c=2.895
def total(R,M):
    G=.355*R; gs=np.array([0,R,c]); hs=np.array([2*(c-R),2*(c-R),0.])         # g=c+0 costs h=0
    A=[[1,1,1]]; res=linprog(hs,A_eq=A,b_eq=[M],A_ub=[gs],b_ub=[G],bounds=[(0,None)]*3); return G+res.fun if res.success else 9
for th in (0,1,1.5,2.0023):
    M=(np.arctan(2.12-th)+np.arctan(2.12+th))/np.pi; Rs=np.linspace(.01,2.82,800); T=[total(R,M) for R in Rs]; i=int(np.argmin(T))
    print('Lemma 3.2(ii) theta=%.4f: mass of J %.4f, smallest mean of g+h for which no witness exists: %.4f at R=%.3f (hypothesis allows 1.002)'%(th,M,T[i],Rs[i]))
