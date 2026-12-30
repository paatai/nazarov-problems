# Curated by Paata Ivanisvili
# One-step inequality in geometric mean form.  For p in H_Lambda and lambda in Lambda let q = p' - i lambda p, X = |q/p|, I=[0,1],
#   T(lambda) = log(sup_I|p|/sup_I|q|) + (1/delta) int_0^delta log X^*(u) du     (X^* decreasing rearrangement: worst set E, |E|=delta).
# Question: min over lambda of T(lambda) <= log(2e(1-delta/2)/delta) ?   (equality for p = (t-z)^N)
import sys, numpy as np
from scipy.optimize import minimize
n = int(sys.argv[1]); N = n - 1
delta = float(sys.argv[2]); trials = int(sys.argv[3]); seed = int(sys.argv[4])
rng = np.random.default_rng(seed)
G = 6000
t = (np.arange(G) + 0.5) / G
m = int(round(delta * G))
target = np.log(2 * np.e * (1 - delta / 2) / delta)

def Tvals(lam, c, full=False):
    e = np.exp(1j * np.outer(t, lam))
    p = e @ c
    ap = np.abs(p)
    sp = ap.max()
    out = []
    for j in range(len(lam)):
        q = e @ (c * (1j * (lam - lam[j])))
        aq = np.abs(q)
        sq = aq.max()
        X = np.log(aq + 1e-300) - np.log(ap + 1e-300)
        if m < G:
            X = -np.partition(-X, m - 1)[:m]
        out.append(np.log(sp / sq) + X.mean())
    return np.array(out)

def build(x):
    lam = np.concatenate([[0.0], np.cumsum(np.abs(x[:N]) + 0.05)])
    zr = x[N:2 * N]; zi = x[2 * N:3 * N]
    z = zr + 1j * zi
    M = np.exp(1j * np.outer(z, lam) - 0)      # rows: zeros (complex allowed)
    M = M / np.abs(M).max(axis=1, keepdims=True)
    vh = np.linalg.svd(M)[2]
    return lam, vh[-1].conj()

def f_all(x):
    try:
        lam, c = build(x)
        T = Tvals(lam, c)
    except Exception:
        return 0.0
    if not np.all(np.isfinite(T)): return 0.0
    return -(T.min() - target)

def f_ext(x):
    try:
        lam, c = build(x)
        T = Tvals(lam, c)
    except Exception:
        return 0.0
    if not np.all(np.isfinite(T)): return 0.0
    return -(min(T[0], T[-1]) - target)

for name, f in (('all', f_all), ('ext', f_ext)):
    best = (1e9, None)
    for tr in range(trials):
        sc = rng.choice([0.3, 1, 3, 8, 20])
        x = np.concatenate([rng.uniform(0, 1, size=N) * sc, rng.uniform(-0.2, 1.2, size=N), rng.normal(size=N) * rng.choice([0, 0.02, 0.2])])
        r = minimize(f, x, method='Nelder-Mead', options=dict(maxiter=200, xatol=1e-3, fatol=1e-4))
        if r.fun < best[0]: best = (r.fun, r.x)
    lam, c = build(best[1])
    print(name, 'n', n, 'delta', delta, 'max over p of (min_lambda T - target) = %.4f' % (-best[0]), 'target %.4f' % target,
          'lam', np.round(lam, 2), 'z', np.round(np.sort_complex(best[1][N:2*N] + 1j * best[1][2*N:3*N]), 3), 'T-target', np.round(Tvals(lam, c) - target, 3))
    sys.stdout.flush()
