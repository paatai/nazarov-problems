# Curated by Paata Ivanisvili
"""Theorem 1 does not need the density: n = 1, mu = density + atoms, random finite families.

Primal over continuous densities beta on a fine partition: an atom at g lies in its own cell of length
eta -> 0, where beta may be 1 at (almost) no cost.  Dual: needles have no atoms, so nu_0 must carry them.
Expected: P(eta) -> W = mass of the atoms in G + W of the absolutely continuous part, and the closed set
A = K \\ (stripes u small intervals around the atoms) satisfies (1) for small eta.
"""
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(2)


def run(eta, delta, F, atoms, wts, dens, Cint):
    pts = [0.0, 1.0] + [t for ab in Cint for t in ab] + [t for f in F for t in f] + list(np.linspace(0, 1, 41))
    for g in atoms:
        pts += [g - eta / 2, g + eta / 2]
    pts = np.unique(pts)
    l, mid = np.diff(pts), 0.5 * (pts[1:] + pts[:-1])
    keep = l > 1e-13
    l, mid = l[keep], mid[keep]
    inC = np.array([any(a <= t <= b for a, b in Cint) for t in mid])
    mu = dens(mid) * l
    at = np.zeros(len(l))
    for g, w in zip(atoms, wts):
        at[np.argmin(np.abs(mid - g))] += w
    cov = np.array([[li / abs(x - z) if min(x, z) < t < max(x, z) else 0.0 for t, li in zip(mid, l)] for x, z in F])
    G = ~inC
    ac = -linprog(-mu[G], A_ub=cov[:, G], b_ub=np.full(len(F), delta), bounds=(0, 1)).fun
    full = -linprog(-(mu + at)[G], A_ub=cov[:, G], b_ub=np.full(len(F), delta), bounds=(0, 1)).fun
    return full, ac


worst = 0.0
for trial in range(12):
    delta = rng.uniform(0.2, 0.8)
    Cint = [(0.0, 0.2), (0.55, 0.62)]
    F = []
    while len(F) < 15:
        a, b = Cint[rng.integers(2)]
        x, z = rng.choice([a, b]), rng.random()
        if abs(x - z) > 0.02:
            F.append((x, z))
    atoms = [0.31, 0.47, 0.83]
    wts = rng.dirichlet([1, 1, 1]) * 0.4
    c0 = rng.random(3)
    dens = lambda t: 0.6 * (0.3 + c0[0] + c0[1] * t + c0[2] * np.sin(5 * t) ** 2) / 2
    r = [run(e, delta, F, atoms, wts, dens, Cint) for e in (1e-2, 1e-3, 1e-5)]
    gaps = [wts.sum() + ac - full for full, ac in r]
    worst = max(worst, gaps[-1])
    if trial < 4:
        print(f"delta={delta:.2f}: (atoms + W_ac) - P(eta) for eta=1e-2, 1e-3, 1e-5: " + ", ".join(f"{g:.2e}" for g in gaps))
print(f"largest gap for eta=1e-5 in 12 random instances: {worst:.1e}")
