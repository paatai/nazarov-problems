# Curated by Paata Ivanisvili
# Sentence after Theorem 5:  rho m2 - j^2 <= int |v| nu(f) f dv <= 2 rho m2   (symmetric f, flux j).
# Also (A.3) for q=1:  int |v| (Q^+ + nu f) dv <= 4 sqrt(2) rho m2, and the mass production
# iint g f f_* <= 2 rho m1 <= rho^2 + rho m2  (used in the remark on the mass flux).
import numpy as np

rng = np.random.default_rng(99)
phi = (np.arange(128) + 0.5) * 2 * np.pi / 128
lo = up = a3 = ms = np.inf
for _ in range(1500):
    n = rng.integers(2, 14)
    xi = rng.normal(size=n) * np.exp(rng.normal(size=n) * rng.uniform(0, 2))
    p = np.abs(rng.normal(size=n)) * np.exp(rng.normal(size=n) * rng.uniform(0, 2))
    w = np.exp(rng.normal(size=n) * rng.uniform(0, 3))
    dot = xi[:, None, None] * xi[None, :, None] + p[:, None, None] * p[None, :, None] * np.cos(phi)
    z = xi**2 + p**2
    S = z[:, None, None] + z[None, :, None]
    g = np.sqrt(np.maximum(S - 2 * dot, 0))
    r = g / 2
    W2 = w[:, None] * w[None, :]
    rho, m2, m1, j = w.sum(), (w * z).sum(), (w * np.sqrt(z)).sum(), (w * xi).sum()
    loss = (W2 * (g * np.sqrt(z)[:, None, None]).mean(axis=2)).sum()
    lo = min(lo, (loss - (rho * m2 - j**2)) / (rho * m2))
    up = min(up, (2 * rho * m2 - loss) / (rho * m2))
    gain_max = (W2 * (g * np.sqrt(S)).mean(axis=2)).sum()
    a3 = min(a3, (4 * np.sqrt(2) * rho * m2 - loss - gain_max) / (rho * m2))
    mass = (W2 * g.mean(axis=2)).sum()
    ms = min(ms, (rho**2 + rho * m2 - mass) / (rho**2 + rho * m2), (2 * rho * m1 - mass) / (rho * m1))
print("margins (must be >= 0): lower %.3e  upper %.3e  (A.3) %.3e  mass %.3e" % (lo, up, a3, ms))
