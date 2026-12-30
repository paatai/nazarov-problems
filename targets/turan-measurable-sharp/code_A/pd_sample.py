# Curated by Paata Ivanisvili
# Random sampling for the pointwise comparison (PD): p in H_Lambda (n real frequencies, N = n-1) with N real zeros z_i in (a,b),
# x = point where |p| is maximal, |p(t)| < |p(x)| for t in [a,b], t != x.   Claim tested: |Phi(t)| >= |Phi(x)| on [a,b], Phi = p/prod(t-z_i).
# One-sided version: x = 0 = left end.
import sys, numpy as np
n = int(sys.argv[1]); N = n - 1
rng = np.random.default_rng(int(sys.argv[2])); trials = int(sys.argv[3]); mode = sys.argv[4]  # 'one' or 'two'
G = 400
worst = []; feas = 0
for tr in range(trials):
    sc = rng.choice([1.0, 2.0, 4.0, 8.0]) * N
    lam = np.sort(rng.uniform(0, 1, size=n)) * sc
    if rng.random() < 0.3:   # clustered
        lam = np.sort(rng.choice(rng.uniform(0, sc, size=2), size=n) + rng.normal(size=n) * 0.3)
    if mode == 'one':
        z = np.sort(rng.uniform(0.02, 1, size=N) if rng.random() < 0.5 else np.clip(rng.normal(0.6, 0.15, size=N), 0.02, 1.2))
        t = np.linspace(0, 1.0, G) * (1.5 * z[-1])
        ix = 0
    else:
        z = np.sort(rng.uniform(-1, 1, size=N))
        t = np.linspace(-1.05, 1.05, G)
    M = np.exp(1j * np.outer(z, lam))
    s, vh = np.linalg.svd(M)[1:]
    if s[-1] < 1e-7: continue
    c = vh[-1].conj()
    v = np.abs(np.exp(1j * np.outer(t, lam)) @ c)
    if mode == 'one':
        if v[0] < 1e-9: continue
        bad = np.where(v[1:] >= v[0])[0]
        k1 = bad[0] + 1 if len(bad) else G
        k0 = 0
        if k1 < 5 or t[k1 - 1] < z[-1]: continue
    else:
        # interval = hull of zeros and of a window where the max is attained at x inside or at an end of the hull
        a, b = z[0], z[-1]
        i0, i1 = np.searchsorted(t, a), np.searchsorted(t, b)
        # extend to a random window containing the zeros
        k0 = rng.integers(0, i0 + 1); k1 = rng.integers(i1, G)
        if k1 - k0 < 10: continue
        ix = k0 + int(np.argmax(v[k0:k1]))
        # strictness: no other point (away from x) with |p| within 1e-3 of the max
        sep = np.abs(t[k0:k1] - t[ix]) > 0.1
        if len(v[k0:k1][sep]) and v[k0:k1][sep].max() > 0.98 * v[ix]: continue
    feas += 1
    d = np.abs(t[k0:k1, None] - z[None, :]); dx = np.abs(t[ix] - z)
    ok = d.min(1) > 5e-3
    w = (np.log(v[k0:k1] / v[ix] + 1e-300) - np.log(np.maximum(d, 1e-300) / dx[None, :]).sum(1))[ok] / N
    worst.append((w.min(), tr, lam, z, t[ix], (t[k0], t[k1 - 1])))
worst.sort(key=lambda q: q[0])
print('mode', mode, 'n', n, 'trials', trials, 'feasible', feas, 'worst (1/N)log|Phi/Phi(x)|:', [round(float(w[0]), 5) for w in worst[:6]])
for w in worst[:2]:
    print('   lam', np.round(w[2], 3), 'z', np.round(w[3], 3), 'x', round(float(w[4]), 3), 'I', np.round(w[5], 3))
