"""Hostile O: independent checks of (1) N.11a  (1/L) int_t^{t+L} z^-b dz <= (t + kappa L)^-b, kappa=(1-b)^(1/b);
(2) the Step-2 bracket of Theorem O.6 for random block densities mu_J <= C m_1 (random step densities), i.e.
   int (x-y)^-b dmu_J <= W (x - zeta_R)^-b  for x > y2   and   int (y-x)^-b dmu_J >= W (zeta_R - x)^-b  for x < y1,
with zeta_R = y2 - kappa W / C, C = ess sup density;  (3) the mirror with zeta_L."""
import numpy as np
rng = np.random.default_rng(2026)
worst1 = np.inf
for b in np.linspace(0.02, 0.98, 49):
    k = (1 - b) ** (1 / b)
    t = np.concatenate([[0.0], np.logspace(-12, 6, 400)])
    A = ((t + 1) ** (1 - b) - t ** (1 - b)) / (1 - b)
    rel = ((t + k) ** (-b) - A) / A
    worst1 = min(worst1, rel.min())
print("N.11a: min relative margin over grid =", worst1)
worst = {"R": np.inf, "L": np.inf, "jR": np.inf, "jL": np.inf}
for trial in range(4000):
    b = rng.uniform(0.02, 0.98); k = (1 - b) ** (1 / b)
    n = rng.integers(1, 30)
    Ltot = rng.uniform(0.3, 3)
    edges = np.sort(np.concatenate([[0.0], rng.uniform(0, Ltot, n - 1), [Ltot]]))
    dens = rng.uniform(0, 1, n) ** rng.uniform(0.2, 5)
    dens[rng.uniform(size=n) < 0.3] = 0.0
    if dens.max() == 0: continue
    nz = np.nonzero(dens)[0]; y1, y2 = edges[nz[0]], edges[nz[-1] + 1]
    C = dens.max(); W = np.sum(dens * np.diff(edges))
    zR, zL = y2 - k * W / C, y1 + k * W / C
    # fine quadrature of the step density
    M = 4000
    ys = np.concatenate([np.linspace(edges[i], edges[i + 1], M // n + 2)[:-1] + 0.5 * (edges[i + 1] - edges[i]) / (M // n + 1) for i in range(n)])
    ws = np.concatenate([np.full(M // n + 1, dens[i] * (edges[i + 1] - edges[i]) / (M // n + 1)) for i in range(n)])
    keep = ws > 0
    ys, ws = ys[keep], ws[keep]
    W = ws.sum()
    zR, zL = y2 - k * W / C, y1 + k * W / C
    for u in np.concatenate([np.logspace(-6, 1, 30)]):
        xr = y2 + u; xl = y1 - u
        lhsR = np.sum(ws * (xr - ys) ** (-b)); rhsR = W * (xr - zR) ** (-b)
        lhsL = np.sum(ws * (ys - xl) ** (-b)); rhsL = W * (zL - xl) ** (-b)
        jR = np.sum(ws * (ys - xl) ** (-b)) - W * (zR - xl) ** (-b)   # Jensen side for zeta_R (left neighbour)
        jL = np.sum(ws * (xr - ys) ** (-b)) - W * (xr - zL) ** (-b)   # Jensen side for zeta_L (right neighbour)
        worst["R"] = min(worst["R"], (rhsR - lhsR) / rhsR)
        worst["L"] = min(worst["L"], (rhsL - lhsL) / rhsL)
        worst["jR"] = min(worst["jR"], jR / (W * (zR - xl) ** (-b)))
        worst["jL"] = min(worst["jL"], jL / (W * (xr - zL) ** (-b)))
print("O.6 Step 2/3 brackets, min relative margins (must be >= -quadrature error):", worst)
