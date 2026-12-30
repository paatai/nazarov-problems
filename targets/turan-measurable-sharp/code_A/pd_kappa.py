# Curated by Paata Ivanisvili
# Pointwise comparison (PD), one-sided: p in H_Lambda, N real zeros z_k in (0,T], 0 the maximum point of |p| on [0,T].
# Claims tested on [0,T]:  mode 0: |p(t)/p(0)| >= prod|1 - t/z_k|;  mode 1 (weaker, enough for the constant 4 by Polya's inequality):
# |p(t)/p(0)| >= prod(|t - z_k|/T).  We record the smallest kappa = S*T/N (S = spread, T >= max z_k) at which the claim fails.
import sys, numpy as np
N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); trials = int(sys.argv[3]); n = N + 1; mode = int(sys.argv[4]) if len(sys.argv) > 4 else 0
G = 300; fails = []; feas = 0; feask = []
for tr in range(trials):
    kap = rng.uniform(1.0, 14.0); S = kap * N
    u = rng.uniform(0, 1, size=n)
    r = rng.random()
    if r < 0.3: u = (rng.random(n) < rng.uniform(0.2, 0.8)) + 0.03 * rng.normal(size=n)
    elif r < 0.5: u = np.arange(n) / N + 0.1 * rng.normal(size=n) / N
    u = np.sort(u); lam = (u - u[0]) / (u[-1] - u[0] + 1e-12) * S
    r = rng.random()
    if r < 0.4: z = np.sort(rng.uniform(0.05, 1, size=N))
    elif r < 0.7: z = np.sort(np.clip(rng.uniform(0.2, 1) + 0.05 * rng.normal(size=N), 0.02, None))
    else:
        c = rng.uniform(0.1, 1, size=2); z = np.sort(c[(rng.random(N) < 0.5).astype(int)] + 0.02 * rng.normal(size=N)); z = np.clip(z, 0.02, None)
    z = z / z[-1]
    if N > 1 and np.min(np.diff(z)) < 2e-3: z = np.sort(z + 4e-3 * np.arange(N)); z = z / z[-1]
    M = np.exp(1j * np.outer(z, lam)); s, vh = np.linalg.svd(M)[1:]
    if s[-1] < 1e-8: continue
    c = vh[-1].conj(); t = np.linspace(0, 1.6, G)
    v = np.abs(np.exp(1j * np.outer(t, lam)) @ c)
    if v[0] < 1e-9: continue
    bad = np.where(v[1:] > v[0])[0]; k1 = bad[0] + 1 if len(bad) else G
    if t[k1 - 1] < 1.0: continue
    feas += 1; feask.append(kap)
    d = np.abs(1 - t[:k1, None] / z[None, :]); ok = d.min(1) > 5e-3
    w = (np.log(v[:k1] / v[0] + 1e-300) - np.log(np.maximum(d, 1e-300)).sum(1)) / N
    w[~ok] = 1e9
    if mode == 1: w = w + np.log(np.maximum(1.0, t[:k1])) - np.log(z).mean()   # T = max(1, t)
    b = np.where(w < -1e-4)[0]
    if len(b):
        T = max(1.0, t[b[0]]); j = b[np.argmin(w[b])]
        fails.append((kap * T, kap, T, w[j], t[j], lam / S, z))
fails.sort(key=lambda q: q[0])
print('mode', mode, 'N', N, 'trials', trials, 'feasible', feas, 'feasible with kappa<6.28:', sum(k < 6.28 for k in feask), 'fails', len(fails))
for f in fails[:5]:
    print('  kappa*T %.3f (kappa %.3f, T %.3f) worst %.4f at t=%.3f' % f[:5], 'lam/S', np.round(f[5], 3), 'z', np.round(f[6], 3))
