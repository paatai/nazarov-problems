# Curated by Paata Ivanisvili
# Minimization of the smallest normalized eigenvalue over (p, s), and larger s.
import numpy as np
from scipy.optimize import minimize
from mat import matrix, normal
rng = np.random.default_rng(5)
def ev(mode, a, om, s): return normal(matrix(np.atleast_1d(s), mode, np.atleast_1d(a), np.atleast_1d(om))[0])
def grid(s0, k=120000):
    out = []
    la = np.r_[rng.uniform(-60, 60, k//3), rng.uniform(-3, 3, k-k//3)]; om = np.where(rng.random(k) < .15, rng.choice([0, np.pi], k), rng.uniform(0, np.pi, k)); a = np.exp(la)
    ok = ~((abs(a-1) < .05) & (om < .05)); a, om = a[ok], om[ok]; e = np.concatenate([ev('o', a[i:i+20000], om[i:i+20000], np.full(len(a[i:i+20000]), s0)) for i in range(0, len(a), 20000)])
    lx = rng.uniform(-60, -1, k//3); ox = rng.uniform(0, np.pi, k//3); ex = np.concatenate([ev('x', np.exp(lx[i:i+20000]), ox[i:i+20000], np.full(len(lx[i:i+20000]), s0)) for i in range(0, len(lx), 20000)])
    return a, om, e, np.exp(lx), ox, ex
for s0 in (1.333, 1.35, 1.3665, 1.385, 1.4, 1.401, 1.402, 1.403, 1.32, 1.3):
    a, om, e, ax, ox, ex = grid(s0); i = np.argsort(e)[:1][0]; best = (9,)
    for i in np.argsort(e)[:6]:
        r = minimize(lambda v: ev('o', np.exp(v[0]), np.arccos(np.cos(v[1])), s0)[0], [np.log(a[i]), om[i]], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-12)); best = min(best, (r.fun, np.exp(r.x[0]), abs(r.x[1])))
    print('s=%.4f: smallest at |p|=%.4g, angle %.3g: %.3e ; near infinity (|p|>1e6) %.3e ; near 0 (<1e-6) %.3e ; near x %.3e ; not positive: %d' % (s0, best[1], best[2], best[0], e[a > 1e6].min(), e[a < 1e-6].min(), ex.min(), int((e <= 0).sum()+(ex <= 0).sum())), flush=True)
