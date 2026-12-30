# Curated by Paata Ivanisvili
# (1) quadrature error of thm12.py in the case n=2, E=[0.709,1], b=0, p with the zero w=1.  (2) Theorem 1.1(c): largest base A with sup_I|p| = (A/|E|)^(n-1) gm_E(p), E = sublevel set (the worst set of its measure).
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize
src = open('thm12.py').read().split('import time;')[0]; sys.argv = ['x', '1']; exec(src)
for K in (160, 640, 2560):
    iv = np.array([[.709, 1.]]); xm, h, w, d = cells(iv, K)
    for g in (.65, .05):
        lam = np.array([0, g]); c = np.array([-np.exp(1j*g), 1]); V, dV = basis(lam, xm); s = (w*celllog(V @ c, dV @ c, h)).sum()
        print('K=%d gap %.2f: D - log(4/|E|) = %.6f' % (K, g, np.log(abs(1-np.exp(1j*g)))-s-np.log(4/d)))
rng = np.random.default_rng(7); N = 3000; t = (np.arange(N)+.5)/N; idx = np.arange(1, N+1); best = {}
def val(par, n):
    lam = np.r_[0, np.cumsum(abs(par[:n-1]))]; c = par[n-1:2*n-1]+1j*par[2*n-1:]; W = np.exp(1j*np.outer(t, lam)); pc = W @ c; p = abs(pc); L = celllog(pc, W @ (1j*lam*c), np.full(N, 1/N)); s = max(p.max(), abs(np.exp(1j*np.outer([0, 1], lam)) @ c).max())
    o = np.cumsum(np.sort(L))/idx; q = (np.log(s)-o)/(n-1)+np.log(idx/N); return -q[60:].max()
import time; t0 = time.time()
while time.time()-t0 < 330:
    n = int(rng.integers(2, 6)); par = np.r_[rng.uniform(0, 1, n-1)*rng.choice([.5, 3, 10, 40]), rng.normal(size=2*n)]
    if rng.random() < .6:
        lam = np.r_[0, np.cumsum(par[:n-1])]; z = rng.random()+rng.normal(size=n-1)*rng.choice([.003, .03, .3]); c = np.linalg.svd(np.exp(1j*np.outer(z, lam)))[2][-1].conj(); par[n-1:] = np.r_[c.real, c.imag]
    r = minimize(val, par, args=(n,), method='Nelder-Mead', options=dict(maxiter=1500)); v = np.exp(-r.fun)
    if v > best.get(n, (0,))[0]: best[n] = (v, np.r_[0, np.cumsum(abs(r.x[:n-1]))].round(2).tolist(), r.x)
for n in sorted(best): print('n=%d largest base %.4f (2e=%.4f, bound 9), frequencies %s' % (n, best[n][0], 2*np.e, best[n][1]))

for n in sorted(best):   # exact control on a much finer grid
    N = 200000; t = (np.arange(N)+.5)/N; idx = np.arange(1, N+1); r = best[n][2]; lam = np.r_[0, np.cumsum(abs(r[:n-1]))]; c = r[n-1:2*n-1]+1j*r[2*n-1:]; W = np.exp(1j*np.outer(t, lam)); pc = W @ c
    L = celllog(pc, W @ (1j*lam*c), np.full(N, 1/N)); o = np.cumsum(np.sort(L))/idx; q = (np.log(abs(pc).max())-o)/(n-1)+np.log(idx/N); k = q[2000:].argmax()+2000; print('n=%d control: base %.4f at |E|=%.4f' % (n, np.exp(q[k]), (k+1)/N))
