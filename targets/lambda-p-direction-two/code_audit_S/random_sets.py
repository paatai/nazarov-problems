# Curated by Paata Ivanisvili
# Evidence only. Random F in {0,1}^r with density (2/3)^{r/2}:
#  (1) lower bounds for lambda_4(F) by power iteration on the 4-linear form (exact integer convolution);
#  (2) the box test |F|^{1/2}(||1+z||_q/2)^r; (3) number of close pairs.
import numpy as np, sys, time
rng = np.random.default_rng(20261221)
def l4(F, r, starts=6, it=60):
    # f=sum c_m z^m; ||f||_4^4 = sum_N |sum_{m+m'=N} c_m c_m'|^2, sums coded in base 3
    w = 3**np.arange(r); code = F @ w
    S = (code[:, None] + code[None, :]).ravel()
    u, inv = np.unique(S, return_inverse=True); n = len(code); best = 0
    for s in range(starts):
        c = np.ones(n) if s == 0 else np.abs(rng.normal(size=n))
        c = c/np.linalg.norm(c); val = 0
        for _ in range(it):
            g = np.bincount(inv, weights=np.outer(c, c).ravel(), minlength=len(u))
            v = (g**2).sum()
            grad = (g[inv].reshape(n, n)*c[None, :]).sum(1)      # derivative of ||f||_4^4 /4
            c = grad/np.linalg.norm(grad)
            if v - val < 1e-10: break
            val = v
        best = max(best, v)
    return best**0.25
t0 = time.time()
for r in range(6, 14):
    d = (2/3)**(r/2); res = []; sz = []
    for trial in range(4 if r < 12 else 2):
        X = ((np.arange(2**r)[:, None] >> np.arange(r)) & 1)
        F = X[rng.random(2**r) < d]
        if len(F) < 2: continue
        res.append(l4(F, r)); sz.append(len(F))
    print('r=%2d  E|F|=%7.1f  |F|=%s  lower bounds for lambda_4: %s   whole cube c(4)^r=%.3f' %
          (r, (4/6**.5)**r, sz, np.round(res, 3), 1.5**(r/4)), flush=True)
print('time %.1f' % (time.time()-t0))
