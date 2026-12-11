"""Hostile audit L: L.10 on random integer weight vectors (units = weight m = 1/N): min unit-unit gap/m (needs >= 1),
min atom-unit gap/(kappa_b W) (needs >= 1), min atom-atom gap/(2 kappa_b^2 max(W,W')) (needs >= 1)."""
import numpy as np
from core import equilibrium, kappa
rng = np.random.default_rng(5)
res_all = []
for trial in range(24):
    b = [0.1, 0.5, 0.9, 0.97][trial % 4]
    n = int(rng.integers(6, 36))
    k = np.ones(n, int)
    na = int(rng.integers(1, max(2, n // 3)))
    pos = rng.choice(n, na, replace=False)
    k[pos] = rng.choice([2, 3, 5, 17, 100, 1000], na)
    c = k / k.sum(); m = 1 / k.sum()
    g, res, _ = equilibrium(c, b, tol=1e-11, maxit=300)
    kb = kappa(b)
    uu = [g[r] / m for r in range(n) if k[r] == 1 and k[(r + 1) % n] == 1]
    au = [g[r] / (kb * max(c[r], c[(r + 1) % n])) for r in range(n) if (k[r] == 1) != (k[(r + 1) % n] == 1)]
    aa = [g[r] / (2 * kb**2 * max(c[r], c[(r + 1) % n])) for r in range(n) if k[r] > 1 and k[(r + 1) % n] > 1]
    res_all.append((min(uu) if uu else np.inf, min(au) if au else np.inf, min(aa) if aa else np.inf, res))
    print(f"beta={b} n={n} atoms={na}: uu/m {res_all[-1][0]:.4f}  au/(kW) {res_all[-1][1]:.3f}  aa/(2k^2W) {res_all[-1][2]:.3f}  res {res:.1e}", flush=True)
a = np.array(res_all)
print(f"overall: min unit-unit/m {a[:,0].min():.4f}; min atom-unit/(kappa W) {a[:,1].min():.3f}; min atom-atom/(2kappa^2 maxW) {a[:,2].min():.3f}; max res {a[:,3].max():.1e}")
