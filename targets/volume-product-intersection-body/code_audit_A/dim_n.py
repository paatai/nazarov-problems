# Remarks on n>=4 (constructor_A.md, Section 7): analogue of Theorem B in isotropic position for the cube and the cross-polytope, n=3,...,8 (own formulas; Monte Carlo on the sphere, 1D integrals for the sections).
import numpy as np
from math import lgamma,log,pi,exp
rng=np.random.default_rng(5); kap=lambda n: exp(n/2*log(pi)-lgamma(n/2+1))
def secs(n,N):
    u=rng.normal(size=(N,n)); u/=np.linalg.norm(u,axis=1)[:,None]; x,w=np.polynomial.legendre.leggauss(1200); L=120.; t=L*(x+1)/2; w=w*L/2; c=np.empty(N); q=np.empty(N)
    for i in range(0,N,500):
        v=u[i:i+500,:,None]*t; c[i:i+500]=2**n/pi*(np.prod(np.sinc(v/pi),1)@w); y=np.prod(1/(1+v*v),1)@w; q[i:i+500]=2**n/exp(lgamma(n))/pi*y
    return c,q
for n in range(3,7):
    c,q=secs(n,3000); V={'cube':(c,2.**n,2*n*2.**(n-1)),'cross-polytope':(q,2.**n/exp(lgamma(n+1)),2**n*n**.5/exp(lgamma(n)))}   # sections, volume, surface area
    for name,(A,vol,S) in V.items():
        A=A/A.mean(); L=log(S/(n*kap(n)))-(n-1)/n*log(vol/kap(n)); J=log(np.mean(A**(n+1)))-(n+1)/n*log(np.mean(A**n)); print(f'n={n} {name:15s} L={L:.5f} J={J:.5f} L/J={L/J:.2f}')
