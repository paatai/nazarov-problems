# Numerical check of Theorem B4 in the plane for the unit ball K of l_q:  m_K = (1/2) div(pi), pi = nearest-point map in the norm.
# Tested: div(pi) >= 0, m_K(U) = |U|, coverage of y by the bodies a + d(a)K with weight dm_K/|d(a)K| lies in [1/gamma(q), gamma(q)].
# Complement of U: finitely many points and the outside of a square (boundary sampled densely). pi is computed by brute force on a grid.
import numpy as np
from math import gamma
rng=np.random.default_rng(3)
def run(q,gam,N=360):
    h=2./N; x=-1+(np.arange(N)+.5)*h; X,Y=np.meshgrid(x,x,indexing='ij')
    t=np.linspace(-1,1,1601); Z=np.concatenate([np.c_[t,-np.ones_like(t)],np.c_[t,np.ones_like(t)],np.c_[-np.ones_like(t),t],np.c_[np.ones_like(t),t],rng.uniform(-.8,.8,(7,2))])
    best=np.full(X.shape,np.inf); P1=np.zeros_like(X); P2=np.zeros_like(X)
    for z in Z:
        D=np.abs(X-z[0])**q+np.abs(Y-z[1])**q; k=D<best; best[k]=D[k]; P1[k]=z[0]; P2[k]=z[1]
    d=best**(1/q)
    div=np.zeros_like(X)                          # flux form of the divergence times h^2, faces at half points
    div[1:-1,1:-1]=((P1[2:,1:-1]-P1[:-2,1:-1])+(P2[1:-1,2:]-P2[1:-1,:-2]))*h/2
    m=div/2; I=(slice(1,-1),slice(1,-1))
    volK=4*gamma(1+1/q)**2/gamma(1+2/q)
    a1,a2,da,ma=X[I].ravel(),Y[I].ravel(),d[I].ravel(),m[I].ravel()
    cov=[]
    for _ in range(300):
        y=rng.uniform(-.85,.85,2); s=(np.abs(a1-y[0])**q+np.abs(a2-y[1])**q)<da**q; cov.append((ma[s]/(volK*da[s]**2)).sum())
    cov=np.array(cov)
    print('q=%.2f  negative part of div %.4f of the total, m(U)/|U| = %.4f, coverage of 300 points: min %.3f  mean %.3f  max %.3f  (allowed %.3f .. %.3f)'%(q,-ma[ma<0].sum()/ma.sum(),ma.sum()/(2-2*h)**2,cov.min(),cov.mean(),cov.max(),1/gam,gam),flush=True)
run(2.0,1.0); run(4.0,3.7321); run(1.5,2.2966); run(8.0,10.1841)
