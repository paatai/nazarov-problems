# Curated by Paata Ivanisvili
"""Linear programs in the plane for the extremal pairs (Theorem 2 a, c).

f is constant on cells (parameter cell) x (height cell).  Constraints
    int_[x,z] f <= delta |x-z|
for sampled pairs.  Compared: (1) all sampled pairs, (2) only the extremal needles,
(3) all pairs outside a neighbourhood of ONE extremal needle.  Theorem 2 predicts
(1) = (2) = 1 - phi(u) and (3) > 1 - phi(u); and that the optimal m in (1) is
carried by the extremal needles.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from cases import ALL, phi

NO, NT, d = 24, 10, 0.4            # 1 - delta = 0.6 is a grid line
rng = np.random.default_rng(5)


def lengths(case, x, z, ns=1500):
    """relative length of [x,z] in every cell (midpoint sampling)"""
    s = (np.arange(ns) + 0.5) / ns
    out = np.zeros((len(x), NO * NT))
    lo, hi = case.omega
    for i in range(len(x)):
        w = x[i] + s[:, None] * (z[i] - x[i])
        h = case.height(w)
        assert np.isfinite(h).all()
        g = h > 1e-9
        if not g.any():
            continue
        o = np.clip(((case.coord(w[g]) - lo) / (hi - lo) * NO).astype(int), 0, NO - 1)
        t = np.clip((h[g] * NT).astype(int), 0, NT - 1)
        out[i] = np.bincount(o * NT + t, minlength=NO * NT) / ns
    return out


def solve(mass, A):
    r = linprog(-mass, A_ub=A, b_ub=np.full(len(A), d), bounds=(0, 1))
    return -r.fun, -r.ineqlin.marginals


for cls in ALL:
    c = cls()
    lo, hi = c.omega
    om = lo + (np.arange(NO) + 0.5) * (hi - lo) / NO
    tt = (np.arange(NT * 200) + 0.5) / (NT * 200)
    et = c.eta(tt).reshape(NT, 200).mean(1) / NT
    mass = (c.sigma(om)[:, None] * et[None, :]).ravel()
    mass *= (1 - c.u) / mass.sum()
    X, Z, ext = [], [], []
    for i in range(NO):            # extremal needles over the cell centres
        X.append(c.point(om[i], 0.0)); Z.append(c.point(om[i], 1.0)); ext.append(i)
    for i in range(NO):            # x on the boundary of C, z anywhere in K
        for j in range(NO):
            for tau in (1.0, 0.7):
                if i == j and tau == 1.0:
                    continue
                X.append(c.point(om[i], 0.0)); Z.append(c.point(om[j], tau)); ext.append(-1)
    for _ in range(900):           # x inside C, also deep inside
        i, j = rng.integers(NO, size=2)
        depth = -rng.choice([0.05, 0.2, 0.5, 0.9])
        if c.name.startswith("E0") or c.name.startswith("E-"):
            depth *= rng.choice([1, 10])
        X.append(c.point(om[i], depth)); Z.append(c.point(om[j], rng.uniform(0.3, 1)))
        ext.append(-1)
    X, Z, ext = np.array(X), np.array(Z), np.array(ext)
    A = lengths(c, X, Z)
    A[:NO] = 0
    for i in range(NO):
        A[i, i * NT:(i + 1) * NT] = 1 / NT
    v1, y1 = solve(mass, A)
    v2, _ = solve(mass, A[:NO])
    target = 1 - phi(c.u, c.kappa, d)
    print(f"{c.name}: 1-phi={target:.5f}  all pairs {v1:.5f}  needles only {v2:.5f}"
          f"  share of m on needles {y1[:NO].sum() / y1.sum():.5f}", flush=True)
    # discrete form of m = eta(1-delta)*sigma: m of a needle lies between the masses
    # (times NT) of its two cells next to the height 1-delta
    cell = mass.reshape(NO, NT) * NT
    l = int(round((1 - d) * NT))
    ok = (y1[:NO] >= cell[:, l - 1] - 1e-9) & (y1[:NO] <= cell[:, l] + 1e-9)
    print(f"    m between the two cell masses at height 1-delta: {ok.sum()} of {NO} needles")
    for k in (0, NO // 3, NO // 2):
        far = np.hypot(*(X - X[k]).T) + np.hypot(*(Z - Z[k]).T) > 0.12
        v3, _ = solve(mass, A[far])
        print(f"    without the pairs near needle {k:2d} ({(~far).sum():3d} removed):"
              f" {v3:.5f}  gain {v3 - v1:+.2e}  (cell mass {mass[k * NT:(k + 1) * NT].sum():.1e})",
              flush=True)
