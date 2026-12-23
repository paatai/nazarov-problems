# Curated by Paata Ivanisvili
"""Goodness of (b_p, J, K_r), b_p = (1 - w2^(2p)) cos 2phi, K_r = {|x2| >= r, |x1 x3| >= r}, J = +-[eta, 1-eta], on random samples; sizes of the exceptional sets."""
import numpy as np
rng = np.random.default_rng(3)
def b(w, p): return (w[..., 0] ** 2 - w[..., 2] ** 2) * sum(w[..., 1] ** (2 * m) for m in range(p))
def frame(x):
    a = np.array([0.31, 0.52, 0.79]) if abs(x @ [0.31, 0.52, 0.79]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(x, a); u /= np.linalg.norm(u); return u, np.cross(x, u)
Y = rng.normal(size=(400000, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]
s = np.linspace(0, 2 * np.pi, 2881)
# p has to be large compared with log(1/eta)/r^2, so that w2^(2p) is negligible on the circles C_x, x in K_r
for r, eta, p in ((0.2, 0.1, 250), (0.1, 0.05, 1000), (0.03, 0.02, 12000)):
    inK = (np.abs(Y[:, 1]) >= r) & (np.abs(Y[:, 0] * Y[:, 2]) >= r); B = b(Y, p) if p <= 60 else (1 - Y[:, 1] ** (2 * p)) * (Y[:, 0] ** 2 - Y[:, 2] ** 2) / (Y[:, 0] ** 2 + Y[:, 2] ** 2)
    good = (np.abs(B) >= eta) & (np.abs(B) <= 1 - eta)
    f = lambda w: (1 - w[..., 1] ** (2 * p)) * (w[..., 0] ** 2 - w[..., 2] ** 2) / (w[..., 0] ** 2 + w[..., 2] ** 2)
    viol = 0; gap = np.inf; dmin = np.inf; tot = 0; ratio = []
    for x in Y[inK][:250]:
        u, v = frame(x); W = np.cos(s)[:, None] * u + np.sin(s)[:, None] * v; F = f(W)
        for mu in np.concatenate([np.linspace(eta, 1 - eta, 4), -np.linspace(eta, 1 - eta, 4)]):
            tot += 1; G = F - mu; i = np.nonzero(G[:-1] * G[1:] < 0)[0]
            if len(i) != 4: viol += 1; continue
            d = []
            for k in i:
                a, c = s[k], s[k + 1]
                for _ in range(40):
                    m = 0.5 * (a + c); w = np.cos(m) * u + np.sin(m) * v
                    if (f(w) - mu) * G[k] > 0: a = m
                    else: c = m
                h = 1e-5; d.append(abs(f(np.cos(m + h) * u + np.sin(m + h) * v) - f(np.cos(m - h) * u + np.sin(m - h) * v)) / (2 * h))
            d = np.sort(d); dmin = min(dmin, d[0]); gap = min(gap, d[2] - d[1]); ratio.append((d[2] - d[1]) / (4 * (1 - mu ** 2) * abs(x[0] * x[2] / x[1])))
    print(f"r={r} eta={eta} p={p}: sphere outside K_r {1-inK.mean():.3f}, shifts outside J {1-good.mean():.3f}; (g2) violations {viol}/{tot}; min |derivative| {dmin:.3f}; min (g3) gap {gap:.4f} (limit bound {4*(1-(1-eta)**2)*r:.4f}); gap/formula in [{min(ratio):.4f},{max(ratio):.4f}]", flush=True)
