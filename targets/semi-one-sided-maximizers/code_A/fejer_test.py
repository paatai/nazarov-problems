# Curated by Paata Ivanisvili
"""Numerical test (evidence only) for a head with one position k: the one-term lemma, its Fejer-smoothed version (which would imply
Conjecture X for K = {k}; it fails), and |hat delta(k)|^2 <= 4 M^2 sum_{i<k} |hat delta(i)|^2 itself (no violation found)."""
import numpy as np
from maxi import deltahat
rng=np.random.default_rng(3)
def ratios(t,m,k):
    """r1 = int |d_{<k}|^2 dmubar/||d_{<k}||^2 (one-term lemma), r2 = same with F_k * mubar, r3 = |d(k)|^2/(4M^2 ||d_{<k}||^2)"""
    M=m.sum(); d=deltahat(t,m,k); p=d[:k]; n2=(abs(p)**2).sum(); lags=np.arange(-(k-1),k); r=np.convolve(p,np.conj(p[::-1]))  # r[l+k-1] = sum p(i+l) conj p(i)
    mu=np.array([(m*np.exp(2j*np.pi*l*t)).sum() for l in lags])/M      # int z^l dmubar
    return (r*mu).sum().real/n2, (r*(1-abs(lags)/k)*mu).sum().real/n2, abs(d[k])**2/(4*M*M*n2)
best=[0,0,0]; arg=[None]*3
for trial in range(20000):
    k=int(rng.integers(1,13)); J=int(rng.integers(1,7)); M=float(np.exp(rng.uniform(-2,3))); t=rng.random(J); m=rng.dirichlet(np.ones(J)*rng.choice([.3,1,5]))*M
    r=ratios(t,m,k)
    for i in range(3):
        if r[i]>best[i]: best[i]=r[i]; arg[i]=(k,t,m)
print('random (20000 cases): max one-term %.4f, max Fejer-smoothed %.4f, max |d(k)|^2/(4M^2 norm) %.4f'%tuple(best))
from scipy.optimize import minimize
for i in (1,2):
    top=0
    for s in range(30):
        k=int(rng.integers(2,11)); J=int(rng.integers(1,min(k,6)+1)); x0=np.concatenate([rng.random(J),rng.normal(0,1,J),[rng.uniform(-1.5,2.5)]])
        def f(x):
            m=np.exp(x[J:2*J]-x[J:2*J].max()); m=m/m.sum()*np.exp(x[-1]); return -ratios(x[:J]%1,m,k)[i]
        r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=6000,xatol=1e-7,fatol=1e-10))
        if -r.fun>top: top=-r.fun; w=(k,r.x)
    m=np.exp(w[1][len(w[1])//2:-1]); print('climb index',i,'max %.6f at k=%d, M=%.3f, atoms %s'%(top,w[0],np.exp(w[1][-1]),np.round(np.sort(w[1][:(len(w[1])-1)//2]%1),3)),flush=True)
