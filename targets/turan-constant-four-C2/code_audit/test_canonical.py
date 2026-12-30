# Curated by Paata Ivanisvili
# Hostile audit, side check (not a claim of the statements file): the inequality used in (7.2),
# log|x-z| - int_E log|t-z| d omega_E(t) <= log(4|I|/|E|) for x in I, E in I=[0,1], z complex; omega_E = density (|Phi|^{1/2}+|Phi|^{-1/2})/(2 pi e) on E, e=|E|/2.
import numpy as np
rng = np.random.default_rng(7); worst = -9; mass = 0; hits = []; cnt = 0
for _ in range(4000):
    K = int(rng.integers(1, 5)); c = np.sort(rng.random(2 * K)); 
    if np.diff(c).min() < 2e-3: continue
    cnt += 1; a, b = c[::2], c[1::2]; e = (b - a).sum() / 2; T = []; W = []; n = 1500
    for i in range(K):  # t = mid + half*sin: removes the inverse square root singularities at the end points
        s = (np.arange(n) + .5) / n * np.pi; t = (a[i] + b[i]) / 2 - (b[i] - a[i]) / 2 * np.cos(s); w = (b[i] - a[i]) / 2 * np.sin(s) * np.pi / n
        P = np.abs(np.prod((t[:, None] - b) / (t[:, None] - a), axis=1)); T.append(t); W.append(w * (P ** .5 + P ** -.5) / (2 * np.pi * e))
    T = np.concatenate(T); W = np.concatenate(W); mass = max(mass, abs(W.sum() - 1))
    z = np.concatenate([rng.random(60), rng.uniform(-1, 2, 60), rng.random(40) + 1j * 10 ** rng.uniform(-3, 1, 40), rng.choice(c, 10)]); x = np.array([0., 1.])
    pot = np.array([W @ np.log(abs(T - q) + 1e-300) for q in z]); v = np.maximum(np.log(abs(z)), np.log(abs(1 - z))) - pot - np.log(4 / (b - a).sum())
    if v.max() > worst: worst = v.max(); hits = (np.round(c, 3), z[v.argmax()])
print(cnt, "sets; total mass error %.1e; largest (left side - right side) = %.4f at" % (mass, worst), hits)
