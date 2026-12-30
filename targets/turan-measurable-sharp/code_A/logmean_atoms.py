# Curated by Paata Ivanisvili
# Conjecture (A): for every probability measure mu on R (no atoms) and t0 real,
#   sup_{p in H_n} [log|p(t0)| - int log|p| dmu] = (n-1) * sup_{h,z} [log|sin(h(t0-z)/2)| - int log|sin(h(t-z)/2)| dmu].
# Random mu = uniform on K small clusters with random masses; n = 3, 4.
import sys, numpy as np
from scipy.optimize import minimize
n = int(sys.argv[1]); K = int(sys.argv[2]); seeds = range(int(sys.argv[3]), int(sys.argv[4])); trials = int(sys.argv[5]); wid = float(sys.argv[6])
N = n - 1
def mk(rng):
    y = np.sort(rng.uniform(0, 1, size=K)); m = rng.dirichlet(np.ones(K) * 2)
    M = 24
    s = (np.arange(M) + 0.5) / M - 0.5
    t = (y[:, None] + wid * s[None, :]).ravel(); w = (m[:, None] * np.ones(M) / M).ravel()
    return t, w, wid / M * 0.5, y, m
def F(lam, c, t, w, eps, t0):
    e = np.exp(1j * np.outer(t, lam)); d = np.exp(-eps * lam)
    a = np.abs(e @ (c * d)); b = np.abs(e @ (c / d)); fl = max(a.max(), b.max()) * (eps / 4) ** (len(lam) - 1)
    L = 0.5 * (np.log(np.maximum(a, fl)) + np.log(np.maximum(b, fl)))
    return np.log(np.abs(np.exp(1j * t0 * lam) @ c) + 1e-300) - w @ L
def best2(t, w, eps, t0, hmax):
    best = (-1e9, None)
    hs = np.concatenate([[1e-3, 0.1, 0.5], np.arange(1, hmax, 0.12)])
    zs = np.linspace(-0.05, 1.05, 441)
    E0 = None
    for h in hs:
        per = 2 * np.pi / h
        z = zs if per > 1.1 else np.linspace(0, per, max(24, int(per / 0.0025)), endpoint=False)
        for yi in (0.0, 0.004):
            zz = z + 1j * yi
            A = np.abs(np.sin(h * (t[:, None] + 1j * eps - zz[None, :]) / 2)); B = np.abs(np.sin(h * (t[:, None] - 1j * eps - zz[None, :]) / 2))
            v = np.log(np.abs(np.sin(h * (t0 - zz) / 2)) + 1e-300) - 0.5 * (w @ (np.log(A) + np.log(B)))
            j = int(np.argmax(v))
            if v[j] > best[0] - 0.3:
                g = lambda x: -(np.log(abs(np.sin(x[0] * (t0 - x[1] - 1j * x[2]) / 2)) + 1e-300) - 0.5 * w @ (np.log(np.abs(np.sin(x[0] * (t + 1j * eps - x[1] - 1j * x[2]) / 2)) + 1e-300) + np.log(np.abs(np.sin(x[0] * (t - 1j * eps - x[1] - 1j * x[2]) / 2)) + 1e-300)))
                r = minimize(g, [h, z[j], yi], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-9, maxiter=300, initial_simplex=np.array([[h, z[j], yi], [h + 0.06, z[j], yi], [h, z[j] + 0.001, yi], [h, z[j], yi + 0.002]])))
                if -r.fun > best[0]: best = (-r.fun, r.x)
    return best
def build(x):
    lam = np.concatenate([[0.0], x[:N]]); lam = lam - lam.mean()
    z = x[N:2 * N] + 1j * x[2 * N:3 * N]
    M = np.exp(1j * np.outer(z, lam)); M = M / np.abs(M).max(axis=1, keepdims=True)
    return lam, np.linalg.svd(M)[2][-1].conj()
if __name__ == '__main__':
    for sd in seeds:
        rng = np.random.default_rng(sd)
        t, w, eps, y, m = mk(rng); t0 = rng.uniform(-0.2, 1.2)
        hmax = 60.0
        b2 = best2(t, w, eps, t0, hmax)
        def f(x):
            try:
                lam, c = build(x)
                if np.abs(lam).max() > 2 * hmax: return 1e3
                return -F(lam, c, t, w, eps, t0)
            except Exception: return 1e3
        bb = (-1e9, None)
        for tr in range(trials):
            steps = rng.uniform(0, 1, size=N) * rng.choice([5, 20, 60])
            zz = rng.choice(y, size=N) + rng.normal(size=N) * wid * 0.3
            x = np.concatenate([steps, zz, rng.normal(size=N) * 1e-3])
            sim = np.vstack([x] + [x + np.eye(3 * N)[i] * (2.0 if i < N else wid * 0.5) for i in range(3 * N)])
            r = minimize(f, x, method='Nelder-Mead', options=dict(maxiter=260 * N, xatol=1e-6, fatol=1e-8, initial_simplex=sim))
            if -r.fun > bb[0]: bb = (-r.fun, r.x)
        lam, c = build(bb[1])
        print('seed', sd, 't0 %.3f' % t0, 'y', np.round(y, 3), 'm', np.round(m, 2), '| atoms*N %.4f' % (N * b2[0]), 'h,z', np.round(b2[1], 3), '| best n-term %.4f' % bb[0], 'diff %.4f' % (bb[0] - N * b2[0]), 'steps', np.round(np.diff(np.sort(lam)), 2))
        sys.stdout.flush()
