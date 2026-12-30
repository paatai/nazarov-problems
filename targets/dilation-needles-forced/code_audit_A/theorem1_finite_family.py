# Curated by Paata Ivanisvili
"""Theorem 1 for n = 1 and FINITE random families F (exact test, no discretisation error).

K=[0,1], C = union of intervals, density p constant on the cells of a partition that contains all end
points of C and of the pairs (x,z) in F.  Then
  primal  P(F) = max sum beta_i p_i l_i,  0<=beta_i<=1 (0 on C), average of beta over [x,z] <= delta,
  dual    W    = min nu0(G) + delta m(F)  with  p_i l_i <= nu0_i + sum_j m_j |[x_j,z_j] cap cell_i|/|x_j-z_j|.
From the primal solution a CLOSED set A is built (an open interval of length beta_i l_i is removed from
every cell) and (1) is checked exactly for A; from the dual solution theta, nu0 and nu_xz are built and
the identity (2) is checked, and then the bound mu(A') >= 1-W is tested on random closed sets A' with (1).
"""
import numpy as np
from scipy.optimize import linprog


def one(rng, delta, nF):
    cuts = np.sort(rng.random(6))
    Cint = [(0.0, 0.15), (cuts[1], min(1.0, cuts[1] + 0.08)), (cuts[4], min(1.0, cuts[4] + 0.05))]
    inC = lambda t: any(a <= t <= b for a, b in Cint)
    F = []
    while len(F) < nF:
        a, b = Cint[rng.integers(3)]
        x = a + (b - a) * rng.choice([0, 1, rng.random()])
        z = rng.random()
        if abs(x - z) > 1e-3:
            F.append((x, z))
    pts = sorted(set([0.0, 1.0] + [t for ab in Cint for t in ab] + [t for f in F for t in f] + list(np.linspace(0, 1, 41))))
    pts = np.array(pts)
    l = np.diff(pts)
    mid = 0.5 * (pts[1:] + pts[:-1])
    keep = l > 1e-12
    l, mid, left = l[keep], mid[keep], pts[:-1][keep]
    p = 0.2 + rng.random(len(l)) * 2 + 2 * mid
    p /= (p * l).sum()
    C = np.array([inC(t) for t in mid])
    g = ~C
    cov = np.array([[li / abs(x - z) if min(x, z) < t < max(x, z) else 0.0 for t, li in zip(mid, l)] for x, z in F])
    pr = linprog(-(p * l)[g], A_ub=cov[:, g], b_ub=np.full(nF, delta), bounds=(0, 1))
    k = int(g.sum())
    du = linprog(np.r_[np.ones(k), delta * np.ones(nF)], A_ub=-np.c_[np.eye(k), cov[:, g].T], b_ub=-(p * l)[g],
                 bounds=(0, None))
    beta = np.zeros(len(l)); beta[g] = pr.x
    # closed set A: remove (left, left+beta*l) from every cell; measure of A on [x,z]
    dens = np.array([1 - (cov[j] * beta).sum() for j in range(nF)])
    ok1 = dens.min() >= 1 - delta - 1e-9
    muA = 1 - (beta * p * l).sum()
    # decomposition with one common theta
    nu0, m = np.maximum(du.x[:k], 0), np.maximum(du.x[k:], 0)
    tot = nu0 + cov[:, g].T @ m
    theta = (p * l)[g] / tot
    ok2 = theta.max() <= 1 + 1e-9
    val = (theta * nu0).sum() + delta * m.sum()
    # random closed sets with (1): scale random beta' until (1) holds
    worst = 1.0
    for _ in range(200):
        bb = np.zeros(len(l)); bb[g] = rng.random(k) ** rng.choice([0.2, 1, 5])
        s = max(1.0, (cov @ bb).max() / delta)
        worst = min(worst, 1 - (bb / s * p * l).sum())
    return muA, 1 - val, ok1, ok2, worst, (p * l)[C].sum(), int((m > 1e-9).sum())


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    mx = 0.0
    for t in range(40):
        delta = rng.uniform(0.15, 0.85)
        nF = int(rng.integers(1, 40))
        muA, b, ok1, ok2, worst, muC, nn = one(rng, delta, nF)
        mx = max(mx, abs(muA - b))
        assert ok1 and ok2 and worst >= b - 1e-9
        if t < 8:
            print(f"delta={delta:.2f}, #F={nF:2d}: mu(C)={muC:.4f}, mu(A) of the closed set={muA:.8f}, 1-W={b:.8f}, "
                  f"needles used={nn}, best of 200 random sets={worst:.4f}")
    print(f"40 random instances: max |inf mu(A) - (1-W)| = {mx:.1e}; (1), theta<=1 and mu(A')>=1-W hold in all of them")
