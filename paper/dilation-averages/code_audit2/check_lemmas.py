# Curated by Paata Ivanisvili
# Attempts to refute Lemma 2.2 (constant 7) and Lemma 4.2 (one segment, all real kappa <= 1). Evidence only.
import numpy as np
rng = np.random.default_rng(5)
# Lemma 2.2: length of {t in I : {phi(t)} < lam}, computed exactly from the roots of phi = integer and phi = integer + lam
def length(a, b, c, lo, hi, lam):
    f = lambda t: a*t*t + b*t + c
    v = -b/(2*a); pts = [lo, hi] + ([v] if lo < v < hi else []); vals = [f(p) for p in pts]; k0, k1 = int(np.floor(min(vals))) - 1, int(np.ceil(max(vals))) + 1
    k = np.arange(k0, k1 + 1, dtype=float); lev = np.concatenate([k, k + lam]); d = b*b - 4*a*(c - lev); d = d[d >= 0]; r = np.sqrt(d)
    t = np.concatenate([(-b - r)/(2*a), (-b + r)/(2*a), [lo, hi]]); t = np.unique(t[(t >= lo) & (t <= hi)]); m = (t[1:] + t[:-1])/2
    return (np.diff(t)*(np.mod(f(m), 1) < lam)).sum()
worst = 0
for _ in range(40000):
    a = np.exp(rng.uniform(0, np.log(3e4))); b = -2*a*rng.uniform(-.5, 1.5); c = rng.random(); lo, hi = np.sort(rng.random(2)); lam = rng.random()
    worst = max(worst, abs(length(a, b, c, lo, hi, lam) - lam*(hi - lo))*a**(1/3))
print('Lemma 2.2: largest error * a^(1/3) in 40000 cases: %.3f  (the lemma has 7)' % worst)
# Lemma 4.2: Lambda_nu(m) for the measure m of the proof against 1 - Phi_kappa(Z)
def Phi(k, r, d): return r**d if k == 0 else (d*r**k + 1 - d)**(1/k)
def density(k, u):
    n = rng.integers(1, 4)
    if k == 1: return np.ones_like(u)
    if k == 0: return np.exp(-np.max([rng.exponential(4)*(u - rng.random()*.8) for _ in range(n)] + [0*u], axis=0))
    g = k/(1 - k)
    if k > 0: h = np.min([rng.uniform(1, 2) - rng.random()*u*rng.uniform(1, 1.5) for _ in range(n)], axis=0); h = np.maximum(h - rng.choice([0, h.min()]), 0)
    else: h = np.max([.02 + rng.exponential(3)*np.maximum(u - rng.random()*.8, 0) + rng.random()*rng.exponential(1) for _ in range(n)], axis=0)
    return h**(1/g)
N = 6000; u = (np.arange(N) + .5)/N; mingap = {}; eq = {}
for k in (-9., -3., -1., -.5, -.1, 0., .1, .25, 1/3, .5, .7, .9, 1.):
    best = np.inf
    for _ in range(1500):
        p = density(k, u); p = p/p.mean(); d = rng.uniform(.02, .98)
        e = np.sort(rng.integers(0, N + 1, 2*rng.integers(1, 6))); C = np.zeros(N, bool)
        for i in range(0, len(e), 2): C[e[i]:e[i + 1]] = True
        if rng.random() < .3: C[:rng.integers(1, N)] = True
        if rng.random() < .3: C = u > rng.random()
        if not C.any(): continue
        Z = p[C].mean()*C.mean()
        if Z <= 0: continue                     # the lemma assumes nu(C) > 0 (it is false for Z = 0, kappa > 0)
        i0 = np.argmax(C); u0 = i0/N; Y = p[i0:].sum()/N; v = p[min(int(d*i0), N - 1)] if i0 else 0
        L = d*(Y - Z) + d*u0*v + np.maximum(p[:i0] - v, 0).sum()/N
        best = min(best, 1 - Phi(k, Z, d) - L)
    mingap[k] = best
print('Lemma 4.2: smallest value of (1 - Phi_kappa(Z)) - Lambda(m), 1500 cases for each kappa (grid error about 1e-3):')
print('  ' + ', '.join('%.2f: %.1e' % kv for kv in mingap.items()))
