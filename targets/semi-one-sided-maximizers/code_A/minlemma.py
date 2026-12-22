# Curated by Paata Ivanisvili
"""Numerical test (evidence only) of (m_k): min over supp mu of |sum_{i<k} hat delta(i) zeta^i|^2 <= sum_{i<k} |hat delta(i)|^2 (k >= 2, masses between 0.3 and 40; in the limit M -> 0 the quotient tends to 1 for every measure)."""
import sys
import numpy as np, time
from maxi import deltahat, val
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def ratio(t,m,k):
    d=deltahat(t,m,k)[:k]; a=np.abs(val(d,t))**2; return a.min()/(np.abs(d)**2).sum(), a/(np.abs(d)**2).sum()
# the counterexample measure of S5b (K={6})
t0=np.array([.3556,.9791,.5985]); m0=11.934*np.array([.167,.673,.16]); print('S5b measure, k=6: min %.4f, at atoms %s'%(ratio(t0,m0,6)[0],np.round(ratio(t0,m0,6)[1],4)))
best=0
for _ in range(60000):
    k=int(rng.integers(2,16)); J=int(rng.integers(1,min(k,6)+1)); M=np.exp(rng.uniform(-1.2,3.2)); t=rng.random(J); m=rng.dirichlet(np.ones(J)*rng.choice([.5,1,4]))*M
    r=ratio(t,m,k)[0]
    if r>best: best=r; arg=(k,t,m)
print('random: max of min ratio %.6f at k=%d, J=%d'%(best,arg[0],len(arg[1])))
top=0; T=time.time()
while time.time()-T<60:
    k=int(rng.integers(2,13)); J=int(rng.integers(1,min(k,6)+1)); x0=np.concatenate([rng.random(J),rng.normal(0,1,J),[rng.uniform(-1,3)]])
    def f(x):
        m=np.exp(x[J:2*J]-x[J:2*J].max()); return -ratio(x[:J]%1,m/m.sum()*np.exp(np.clip(x[-1],-1.2,3.7)),k)[0]
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=3000,maxfev=4000,xatol=1e-8,fatol=1e-11))
    if -r.fun>top: top=-r.fun; w=(k,J,r.x)
k,J,x=w; m=np.exp(x[J:2*J]-x[J:2*J].max()); m=m/m.sum()*np.exp(np.clip(x[-1],-1.2,3.7)); print('climb: max of min ratio %.8f at k=%d, t=%s, m=%s, all ratios %s'%(top,k,np.round(x[:J]%1,4),np.round(m,4),np.round(ratio(x[:J]%1,m,k)[1],5)))
