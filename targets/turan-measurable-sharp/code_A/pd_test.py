# Curated by Paata Ivanisvili
# Pointwise domination test (PD0).  p(t) = det(e^{i lam_j t_k}) with real zeros z_1..z_N in (0,T), |p(t)| < |p(0)| on (0,T].
# Phi(t) = p(t)/prod(t - z_i).  Most negative value of (1/N) log|Phi(t)/Phi(0)| for 0 <= t <= T.
import sys, numpy as np
from scipy.optimize import minimize

def coeffs(lam, z):
    M = np.exp(1j * np.outer(z, lam))
    u, s, vh = np.linalg.svd(M)
    return vh[-1].conj(), s

def analyse(lam, z, M=1500):
    N = len(z)
    c, s = coeffs(lam, z)
    if s[-1] < 1e-8:
        return None
    zmax = max(z)
    t = np.linspace(0, 1.6 * zmax, M)
    v = np.abs(np.exp(1j * np.outer(t, lam)) @ c)
    if v[0] < 1e-10:
        return None
    a = v / v[0]
    bad = np.where(a[1:] >= 1 - 1e-12)[0]
    k = bad[0] + 1 if len(bad) else M
    T = t[k - 1]
    if T < zmax or k < 10:
        return None
    tt = t[:k]
    d = np.abs(tt[:, None] - z[None, :])
    lp = np.log(np.maximum(d, 1e-300) / z[None, :]).sum(1)
    ok = d.min(1) > 2e-3 * zmax
    w = (np.log(a[:k] + 1e-300) - lp)[ok] / N
    j = int(np.argmin(w))
    return w[j], tt[ok][j], T

def unpack(x, N):
    lam = np.concatenate([[0.0], np.cumsum(np.abs(x[:N]) + 1e-2)])
    z = np.abs(x[N:]) + 1e-3
    return lam, z

if __name__ == '__main__':
    n = int(sys.argv[1]); N = n - 1
    rng = np.random.default_rng(int(sys.argv[2])); trials = int(sys.argv[3])
    def f(x):
        lam, z = unpack(x, N)
        r = analyse(lam, z)
        return 1.0 if r is None else r[0]
    feas = 0; best = []
    for tr in range(trials):
        scale = rng.choice([1.0, 3.0, 6.0, 12.0])
        x = np.concatenate([rng.uniform(0.05, 1, size=N) * scale, rng.uniform(0.05, 1, size=N)])
        v0 = f(x)
        if v0 < 0.9:
            feas += 1
            best.append((v0, x))
    best.sort(key=lambda q: q[0])
    out = []
    for v0, x in best[:8]:
        r = minimize(f, x, method='Nelder-Mead', options=dict(maxiter=400, xatol=1e-4, fatol=1e-6))
        out.append((r.fun, r.x, v0))
    out.sort(key=lambda q: q[0])
    print('n', n, 'trials', trials, 'feasible', feas)
    for v, x, v0 in out[:4]:
        lam, z = unpack(x, N)
        r = analyse(lam, z, M=20000)
        print('  start %.4f -> %.4f' % (v0, v), 'fine', r, 'lam', np.round(lam, 2), 'z', np.round(np.sort(z), 3))
    sys.stdout.flush()
