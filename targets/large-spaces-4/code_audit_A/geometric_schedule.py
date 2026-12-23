# Curated by Paata Ivanisvili
# Improvement of Theorem 1 found in the audit: thresholds r_i = (1 - 6 eta)^i in place of equal decrements followed by halving.
# (1) the one-step inequality for complex scalars and with the exact ratio r'/r = 1 - 6 eta;
# (2) the two bounds for L(K) in terms of l = ln ln(em), which can be huge.
import numpy as np
rng = np.random.default_rng(99)
def phi(mu, r, th): return np.minimum(1.0, (np.maximum(r - mu, 0) / th) ** 2)
worst = -9
for t in range(6000):
    m = int(rng.integers(3, 1500)); cplx = t % 2 == 0
    a = np.abs(rng.normal(size=m)) ** rng.uniform(0.3, 3) + 1e-3; a /= np.linalg.norm(a)
    eta = rng.uniform(1e-3, 0.99 / 6); r = rng.uniform(0.05, 2); rl = (1 - 6 * eta) * r; th = r - rl
    ph = np.exp(2j * np.pi * rng.uniform(size=m)) if cplx else rng.choice([-1.0, 1.0], size=m)
    mod = np.where(rng.uniform(size=m) < rng.uniform(0, .5), rng.uniform(0, rl, size=m), rl + th * rng.uniform(0, 1.5, size=m) ** rng.uniform(.3, 4))
    v = a * mod * ph; S = mod < rl
    if not S.any(): continue
    B = S & (rng.uniform(size=m) < rng.choice([1.0, 0.5]))          # a finite part B of the failing set S
    if not B.any(): continue
    d = (a[B] ** 2).sum(); T = 3 * r * np.sqrt(d); b = np.where(B, a, 0) / np.sqrt(d)
    e = np.zeros(m); q = rng.uniform(); off = np.where(~B)[0]
    if len(off):                                                       # adversary: push the coordinates nearest to rl below it
        need = np.maximum(np.abs(v[off]) - rl * a[off], 0) / T + 1e-12
        o = np.argsort(need / a[off]); k = np.searchsorted(np.cumsum(need[o] ** 2), q * eta ** 2); e[off[o[:k]]] = need[o[:k]]
        if rng.uniform() < 0.3: e[off] = np.abs(rng.normal(size=len(off))); e *= np.sqrt(q) * eta / np.linalg.norm(e)
    on = rng.permutation(np.where(B)[0]); k = np.searchsorted(np.cumsum(b[on] ** 2), eta ** 2 - (e ** 2).sum())
    w = b + e; w[on[:k]] = 0
    assert np.linalg.norm(w - b) <= eta * (1 + 1e-9)
    u = np.where(e > 0, -v / np.maximum(np.abs(v), 1e-300), np.exp(2j * np.pi * rng.uniform(size=m)) if cplx else rng.choice([-1.0, 1.0], size=m))
    if rng.uniform() < 0.5: u = u * (np.exp(2j * np.pi * rng.uniform(size=m)) if cplx else rng.choice([-1.0, 1.0], size=m))
    p = T * w * u
    F = lambda x: (a ** 2 * phi(np.abs(x) / a, r, th)).sum()
    worst = max(worst, (0.5 * (F(v + p) + F(v - p)) - F(v) + d / 2) / d)
print('one step, ratio 1 - 6 eta, real and complex, finite part B of S: max of (mean - (Phi - delta/2))/delta = %.4f (must be <= 0)' % worst)

# (2) l = ln ln(em).  eta = (2 eps)^(1/2).  Report: C (1 + (exp(l) exp(-c0/sqrt(eps)))^kappa), here with its true X = (3/2)^(1/(12 eta)).
# Audit: (1 + small) (1 - 6 eta)^(-I), I = 1 + l/ln(3/2).  Only the factors that depend on m are printed (natural logarithms of them).
k = np.log(2) / np.log(1.5)
print('ln of the m-dependent factor of the bound for L(K):   eps | l = lnln(em) | report | audit')
for eps in (1e-5, 1e-6, 1e-8):
    eta = np.sqrt(2 * eps)
    for l in (10, 100, 1e3, 1e4, 1e5):
        rep = max(0.0, k * (l - np.log(1.5) / (12 * eta)))
        aud = -np.log(1 - 6 * eta) * (1 + l / np.log(1.5))
        print('  %.0e  %8.0f  %12.3f  %12.3f' % (eps, l, rep, aud))
