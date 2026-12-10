"""Hostile audit E: locate the negative second differences seen for beta = 0.8 in test_energy_discrete.py.

Re-runs the same random competitors (same seed) and, for each path with a negative second difference,
prints its size and splits Phi(mu_s) into the interaction part and the exterior part -int G dmu_s,
so that a genuine failure of convexity can be told apart from rounding.
"""
import numpy as np
import mpmath as mp
from test_energy_discrete import setup, Psi_P

mp.mp.dps = 30
beta, delta, I = 0.8, 0.2, (-0.4, 5.6)
q, c, P = setup(beta, delta)
V0 = lambda x: sum(cs * Psi_P(beta, x - qs, P) for cs, qs in zip(c, q))
atoms = []
for m in range(-3, 4):
    for cs, qs in zip(c, q):
        t = qs + P * m
        if I[0] < t < I[1]:
            atoms.append((float(t), cs))
atoms.sort()
X0 = np.array([t for t, _ in atoms])
w = np.array([float(x) for _, x in atoms])


def G(x):
    return V0(x) - sum(wt * abs(mp.mpf(x) - t) ** (1 - beta) for t, wt in atoms) / (1 - beta)


def parts(Y):
    Y = np.asarray(Y, dtype=float)
    D = np.abs(Y[:, None] - Y[None, :])
    inter = -np.sum(np.outer(w, w) * D ** (1 - beta)) / (2 * (1 - beta))
    ext = -sum(float(wv) * float(G(y)) for y, wv in zip(Y, w))
    return inter, ext


rng = np.random.default_rng(20261210)
# replay the random draws of test_energy_discrete.run for beta=0.5 and 0.3 first (same generator state)
n = len(X0)
lo, hi = I


def draws(rng):
    out = []
    for trial in range(60):
        kind = trial % 3
        if kind == 0:
            Y1 = np.sort(rng.uniform(lo, hi, n))
        elif kind == 1:
            Y1 = np.sort(np.clip(X0 + rng.normal(0, 0.3, n), lo, hi))
        else:
            u, v = np.sort(rng.uniform(lo, hi, 2))
            Y1 = np.clip(X0, u, v)
        out.append((kind, Y1))
    return out


draws(rng)  # beta = 0.5
draws(rng)  # beta = 0.3
for trial, (kind, Y1) in enumerate(draws(rng)):
    ss = np.linspace(0, 1, 11)
    vals = [parts((1 - s) * X0 + s * Y1) for s in ss]
    tot = np.array([a + b for a, b in vals])
    d2 = np.diff(tot, 2)
    if d2.min() < -1e-9:
        inter = np.array([a for a, _ in vals]); ext = np.array([b for _, b in vals])
        print(f"trial {trial} kind {kind}: min 2nd diff total {d2.min():.3e}, "
              f"interaction {np.diff(inter, 2).min():.3e}, exterior {np.diff(ext, 2).min():.3e}")
        print("   Y1 =", np.round(Y1, 4))
        print("   min distance to the nearest exterior atoms (-1.2, 6.0) along path:",
              round(min(np.min((1 - s) * X0 + s * Y1) + 1.2 for s in ss), 4),
              round(min(6.0 - np.max((1 - s) * X0 + s * Y1) for s in ss), 4))
        # check order preservation along the path
        ok = all(np.all(np.diff((1 - s) * X0 + s * Y1) >= -1e-15) for s in ss)
        print("   order preserved along the path:", ok)
        # finer check of convexity of -G at the points visited
        pts = np.unique(np.concatenate([(1 - s) * X0 + s * Y1 for s in ss]))
        h = 1e-3
        g2 = [float((G(x + h) - 2 * G(x) + G(x - h)) / h ** 2) for x in pts]
        print(f"   max G'' at visited points: {max(g2):.3e}")
