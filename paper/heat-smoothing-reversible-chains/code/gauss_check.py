# Curated by Paata Ivanisvili
# Theorem 7.4 (sharp form) in one variable, and the inequality ||e^{uN}K||_{L^r(gamma)} <= N_tau(K) for polynomials K, r = p'
import numpy as np
from numpy.polynomial.hermite_e import hermegauss,hermeval
rng=np.random.default_rng(3); x,w=hermegauss(120); w=w/w.sum(); z,v=hermegauss(60); v=v/v.sum()
m1=9; m2=9; m3=0
for it in range(6000):
    n=rng.integers(1,9); c=(rng.normal(size=n+1)+1j*rng.choice([0,1])*rng.normal(size=n+1))*rng.choice([0,1],size=n+1,p=[.4,.6]); c[-1]=1; c=c/np.sqrt([float(np.prod(np.arange(1,k+1))) for k in range(n+1)]); k=np.arange(n+1)
    p=rng.choice([2.,2.2,2.5,3,4,6,10]); f=hermeval(x,c); Nf=hermeval(x,c*k); I=(w*abs(f)**(p-2)*(np.conj(f)*Nf).real).sum()/(w*abs(f)**p).sum(); t=rng.choice([.02,.1,.3,.7,1.5,3]); g=hermeval(x,c*np.exp(-t*k)); lr=np.log((w*abs(g)**p).sum()/(w*abs(f)**p).sum())/p
    m1=min(m1,(lr+p/4*I*np.log(1+2*(p-1)/p*(np.exp(2*t)-1)))/t); m2=min(m2,(lr+(p-1)*t*I)/t)
    if it<1500:
        r=p/(p-1); T=rng.choice([.05,.3,1.]); X=np.exp(2*T); u=.5*np.log(1+r/2*(X-1)); Y,E=np.meshgrid(z*np.sqrt((X+1)/2),z*np.sqrt((X-1)/2)); W=np.outer(v,v); K=hermeval(Y+1j*E,c); G=hermeval(x,c*np.exp(u*k)); m3=max(m3,((w*abs(G)**r).sum()/(W*abs(K)**r).sum())**(1/r))
print('first inequality: least (log quotient)/t = %.2e, second: %.2e (both >= 0 up to rounding); polynomials: largest quotient %.6f (<= 1, up to quadrature error)'%(m1,m2,m3))
