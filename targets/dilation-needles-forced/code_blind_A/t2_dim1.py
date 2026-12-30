# Curated by Paata Ivanisvili
"""Dimension one: linear program for functions against open sets (Theorem 1).

K = [0,1], C a union of intervals, F a list of pairs (x,z).  Value of the program
    max int f dmu,  0 <= f <= 1 on K minus C,  int_[x,z] f <= delta |x-z| on F,
its dual (needles), and an open set built from the optimal f by the rule
    B = {0 < frac(t^2/eps) < (1-e) f(t)}.
"""
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(3)
M = 200                       # cells of K
edges = np.linspace(0, 1, M + 1)
mid = (edges[1:] + edges[:-1]) / 2
h = 1.0 / M


def run(name, Cint, rho, pairs, delta):
    inC = np.zeros(M, bool)
    for l, r in Cint:
        inC |= (mid > l) & (mid < r)
    mass = rho(mid) * h
    mass /= mass.sum()
    G = np.where(~inC)[0]
    rows, rhs, good = [], [], []
    for x, z in pairs:
        if x == z:
            continue
        a, b = min(x, z), max(x, z)
        cov = np.clip(np.minimum(edges[1:], b) - np.maximum(edges[:-1], a), 0, None)
        rows.append(cov[G])
        rhs.append(delta * abs(x - z))
        good.append((x, z))
    A = np.array(rows)
    res = linprog(-mass[G], A_ub=A, b_ub=rhs, bounds=(0, 1))
    f = np.zeros(M)
    f[G] = res.x
    val = -res.fun
    # dual: multipliers y (per pair) and upper bound multipliers (nu_0)
    y = -res.ineqlin.marginals
    nu0 = -res.upper.marginals
    dual = nu0.sum() + float(np.dot(y, rhs))
    # open set from f
    fine = 200_000
    t = (np.arange(fine) + 0.5) / fine
    cell = np.minimum((t * M).astype(int), M - 1)
    dens = mass[cell] * M / 1.0
    out = []
    for eps in (1e-3, 1e-4):
        q = np.mod(t * t / eps, 1.0)
        B = (q > 0) & (q < 0.97 * f[cell]) & ~inC[cell]
        cB = np.concatenate([[0], np.cumsum(B) / fine])
        slack = min(
            delta * abs(x - z) - abs(np.interp(z, np.linspace(0, 1, fine + 1), cB)
                                     - np.interp(x, np.linspace(0, 1, fine + 1), cB))
            for x, z in good if abs(x - z) > 0.02)
        out.append((eps, float((dens * B).sum() / fine), float(slack)))
    print(f"{name}: primal {val:.6f}  dual {dual:.6f}  mu(G) {mass[G].sum():.6f}")
    for eps, m, s in out:
        print(f"    open set eps={eps:g}: mu(B)={m:.6f}, min slack over long pairs {s:+.5f}")
    return val


g = np.linspace(0, 1, 41)
s, d = 0.3, 0.4
allp = [(x, z) for x in g if x <= s + 1e-9 for z in g]
v = run("C=[0,.3], uniform, all pairs", [(0, s)], lambda t: 1 + 0 * t, allp, d)
print("    expected delta*(1-s) =", d * (1 - s))
v = run("C=[0,.3], density t^2, all pairs", [(0, s)], lambda t: t**2, allp, d)
sp = d * s + 1 - d
print("    expected (extremal) 1-(d s+1-d)^3 =", 1 - sp**3)
C2 = [(0, .2), (.7, .75)]
p2 = [(x, z) for x in g if (x <= .2 + 1e-9 or .7 - 1e-9 <= x <= .75 + 1e-9) for z in g]
run("two intervals, wavy density, all pairs", C2, lambda t: 1.2 + np.sin(9 * t), p2, 0.35)
sel = [p2[i] for i in rng.choice(len(p2), 12, replace=False)] + [(0.1, 0.1)]
run("two intervals, 12 random pairs and a pair x=z", C2, lambda t: 1.2 + np.sin(9 * t), sel, 0.35)
