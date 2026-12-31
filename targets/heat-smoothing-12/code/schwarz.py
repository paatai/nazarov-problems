# Curated by Paata Ivanisvili
# fixed time decay on product spaces without hypercontractivity: ||P_t f||_p <= e^{-d(t-t_p)}||f||_p, t_p = pi|p-2|/(2 sqrt(p-1)), f in T_d.  (1) contractivity of E+w(I-E) for w = e^{-z}, |arg z| <= theta_p, on n points with arbitrary weights; (2) sup over T_d on small spaces
import numpy as np, math
from scipy.optimize import minimize
rng=np.random.default_rng(0);worst=0
for p in (3.,4.,10.):
    th=math.atan(2*math.sqrt(p-1)/(p-2));w0=0
    for t in range(4000):
        n=rng.integers(2,6);nu=np.exp(rng.normal(size=n)*rng.choice([1,4]));nu/=nu.sum();f=(rng.normal(size=n)+1j*rng.normal(size=n))*np.exp(rng.normal(size=n)*rng.choice([0,2]));z=np.exp(rng.uniform(-4,2))*np.exp(1j*th*rng.choice([-1,1,rng.uniform(-1,1)]));w=np.exp(-z);m=(nu*f).sum();g=m+w*(f-m);w0=max(w0,((nu*abs(g)**p).sum()/(nu*abs(f)**p).sum())**(1/p))
    tp=math.pi*(p-2)/(2*math.sqrt(p-1));print('p %g: theta_p %.3f, max ||(E+w(I-E))f||/||f|| = %.6f ; t_p = %.3f, disc radius e^{-t_p} = %.3f'%(p,th,w0,tp,math.exp(-tp)))
