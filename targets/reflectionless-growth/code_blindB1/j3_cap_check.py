"""Evidence for J3 step (v) and the decomposition in (vi), for radial step functions F with F(t) <= Lam t^s.
(v):  P_N = sum_{i>=N} q^i M0 r_i^{-s-1} <= C2 Lam / r_N,  C2 = (s+1) q/(q-1).
(vi): I(p, r_{j+1}) = int_{r >= r_{j+1}} r^{-s-1} dmu <= q P_{j+1}.
q is taken moderately large (the true q = 1+eta0 is ~1+5e-7) only to keep the index ranges small; both
inequalities are proved for every q > 1. Sums are truncated at the end of the simulated range, which can
only lower P (so (v) is tested conservatively only for N far from the end). Evidence only.
"""
import numpy as np

rng = np.random.default_rng(3)
worst_v, worst_vi = 0.0, 0.0
for trial in range(300):
    s = rng.uniform(1.0, 2.0); Lam = 1.0; q = rng.choice([1.05, 1.3, 2.0])
    # atoms on spheres of radii t_k (log-uniform, sorted), masses random but F(t_k) <= Lam t_k^s
    tk = np.sort(np.exp(rng.uniform(0, np.log(1e6), 400)))
    masses = np.exp(rng.normal(0, 3, 400)) * rng.random(400) ** 4
    F = np.cumsum(masses)
    F = np.minimum(F, Lam * tk ** s)
    F = np.maximum.accumulate(F)
    F = np.minimum(F, Lam * tk ** s)
    if np.any(np.diff(F) < -1e-12):
        continue
    dm = np.diff(np.concatenate([[0.0], F]))
    rho0 = tk[0]; M0 = F[0]
    # stopping radii
    r = [rho0]; i = 1
    while True:
        idx = np.searchsorted(F, q ** i * M0 * (1 - 1e-13))
        if idx >= len(F):
            break
        r.append(max(tk[idx], rho0)); i += 1
    r = np.array(r); n = len(r)
    x = q ** np.arange(n) * M0 * r ** (-s - 1)
    P = np.cumsum(x[::-1])[::-1]
    C2 = (s + 1) * q / (q - 1)
    for N in range(0, max(1, n - 20)):
        worst_v = max(worst_v, P[N] * r[N] / (C2 * Lam))
    for j in range(0, n - 21):
        Ij = np.sum(dm[tk >= r[j + 1]] * tk[tk >= r[j + 1]] ** (-s - 1))
        worst_vi = max(worst_vi, Ij / (q * P[j + 1]))
print(f"max over trials of P_N r_N/(C2 Lam)     = {worst_v:.4f}   (claim (v): <= 1)")
print(f"max over trials of I(p,r_(j+1))/(q P_(j+1)) = {worst_vi:.4f}   (claim (vi) decomposition: <= 1)")
