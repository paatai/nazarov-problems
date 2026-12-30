# Curated by Paata Ivanisvili
# Theorem 5, Section 7: lower bounds for h_{m,d} (floating point, no proof), to test the remark on the best m.
# Symmetric admissible functions T = min( sqrt(q_m), min_i <c_i sorted decreasing, w sorted increasing> ), c_i >= 0:
# start: tangent planes of the concave 1-homogeneous function sqrt(q_m);  a minimum of concave functions, 0 <= T <= sqrt(q_m).  Subgradient ascent (Adam) for int T^{k+1}/int T^k, k = d-m.
import numpy as np, sys
from scipy.stats import qmc
from scipy.optimize import brentq
from scipy.integrate import quad
def cd(d):
    f = lambda g: quad(lambda t: (t-g)*t**(d-2)*np.sqrt(1-t*t), (d+1)*g/d, 1, epsabs=1e-13)[0]-((d+1)*g/d)**d/((d-1)*d*(d+1))
    return brentq(f, 0.2, d/(d+1)-1e-9)
def sample(m, logn, seed):
    u = np.sort(qmc.Sobol(m, seed=seed).random_base2(logn), axis=1)      # spacings of sorted uniforms: uniform on W_m
    w = np.diff(np.c_[np.zeros(len(u)), u, np.ones(len(u))], axis=1); return np.sort(w, axis=1)
def T_of(c, w):
    L = w @ c.T; j = L.argmin(1); l = L[np.arange(len(w)), j]; r = np.sqrt((1-(w**2).sum(1))/2)
    return np.where(l < r, l, r), np.where(l < r, j, -1)
def run(m, d, K=16, steps=1200, seed=0):
    k = d-m; w = sample(m, 14, 1); rng = np.random.default_rng(seed)
    w0 = sample(m, 4, seed+5)[:K]; c = (1-w0)/(2*np.sqrt((1-(w0**2).sum(1))/2))[:, None]*rng.uniform(.93, 1, (K, 1)); a = np.zeros_like(c); b = np.zeros_like(c); best = (0, None)
    for it in range(1, steps+1):
        T, j = T_of(c, w); I1, I0 = (T**(k+1)).mean(), (T**k).mean(); v = I1/I0
        if v > best[0]: best = (v, c.copy())
        G = (k+1)*T**k/I1-k*T**(k-1)/I0; g = np.zeros_like(c)
        for i in range(K):
            s = j == i; g[i] = (G[s, None]*w[s]).sum(0)/len(w)
        a = .9*a+.1*g; b = .999*b+.001*g*g; lr = 0.006*(1-it/steps)+1e-5
        c = np.sort(np.maximum(c+lr*(a/(1-.9**it))/(np.sqrt(b/(1-.999**it))+1e-12), 0), axis=1)[:, ::-1].copy()
    w2 = sample(m, 18, 77); T, _ = T_of(best[1], w2); T0 = np.sqrt((1-(w2**2).sum(1))/2)       # fresh points
    q = lambda T: k/(k+1)*(T**(k+1)).mean()/(T**k).mean()
    return q(T0), q(T)
for d in range(4, 14):
    row = ['d=%d  m=1: %.5f' % (d, cd(d)/2)]
    for m in range(2, min(d-1, 7)):
        up = (d-m)/(d-m+1)*np.sqrt(m/(2*(m+1)))
        if abs(m-(d-1)/2) > 1.6: continue
        r = max((run(m, d, seed=s) for s in range(2)), key=lambda x: x[1]); row.append('m=%d: %.5f (T_0 %.5f)' % (m, r[1], r[0]))
    print('   '.join(row), flush=True)
