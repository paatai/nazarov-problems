"""Numerical evidence for blind_reconstruction.md (single-threaded; evidence only, not proof).

Part A: P3(b) closed-form inequalities and the regime statements of section 3.3, on a grid.
Part B: P4 -- linear-programming search for configurations (m, a, mu') maximizing U_{mu'}(a) - M subject to
        m log|z-a| + U_{mu'}(z) - M <= 0 on the circle, compared with min{m log(1/(1-a^2)), m log(e/m)} and with the
        duality bound min_t F(t) of Lemma 4.1.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
from scipy.optimize import linprog


def log_cap_pseudo_disc(m, t):
    """log cap A_t for u = m log|phi_a|, |a| = (1-m)/(1+m) (mass-one Moebius family)."""
    beta = 4 * m / (1 + m) ** 2
    rho2 = np.exp(-2 * t / m)
    return -t / m + np.log(beta) - np.log1p(-rho2 * (1 - beta))


def part_a():
    worst_up, worst_lo, worst_iii_lo, worst_iii_up = -np.inf, -np.inf, np.inf, -np.inf
    for c in [0.05, 0.2, 0.5, 0.8, 0.95]:
        for m in np.geomspace(1e-6, 1.0, 120):
            for L in np.geomspace(1e-3, 1e3, 120):
                d = m * L
                lE = log_cap_pseudo_disc(m, d)
                lA = log_cap_pseudo_disc(m, c * d)
                for g in np.linspace(c, 1.0, 7):
                    lhs = lA - g * lE
                    rhs = (g - c) * L + (1 - g) * np.log(4 * m) - np.log1p(-np.exp(-2 * c * L))
                    worst_up = max(worst_up, lhs - rhs)
                beta = 4 * m / (1 + m) ** 2
                lo = (1 - c) * np.log(beta) + c * np.log1p(-np.exp(-2 * L))
                worst_lo = max(worst_lo, lo - (lA - c * lE))
                Lam = -lE
                if L >= 1:
                    r = (lA - c * lE) - (1 - c) * np.log(d / Lam)
                    worst_iii_lo = min(worst_iii_lo, r - np.log(0.85))
                    if L >= np.log(1 / beta):
                        bound = (1 - c) * np.log(8) - np.log1p(-np.exp(-2 * c))
                        worst_iii_up = max(worst_iii_up, r - bound)
    print("Part A (all should be <= 0 / >= 0 as labelled):")
    print(f"  max log(ratio_gamma / claimed upper bound)       = {worst_up:.3e}   (<= 0)")
    print(f"  max log(claimed lower bound / ratio_c)           = {worst_lo:.3e}   (<= 0)")
    print(f"  min log(ratio / (0.85 (d/Lam)^(1-c))), L >= 1    = {worst_iii_lo:.3e}   (>= 0)")
    print(f"  max log(ratio / upper (iii)), L >= max(1,log1/b) = {worst_iii_up:.3e}   (<= 0)")
    # regime where (iii) is not two-sided: L = 1 fixed, m -> 0
    c = 0.5
    print("  regime L=1, c=0.5: m, ratio/(d/Lam)^(1-c)  (grows like log(1/m)^(1-c))")
    for m in [1e-2, 1e-4, 1e-8, 1e-16]:
        d = m
        lE = log_cap_pseudo_disc(m, d)
        lA = log_cap_pseudo_disc(m, c * d)
        r = np.exp((lA - c * lE) - (1 - c) * np.log(d / (-lE)))
        print(f"    m={m:.0e}  ratio/(d/Lam)^(1-c) = {r:.3f}   log(1/m)^(1-c) = {np.log(1/m)**(1-c):.3f}")


def duality_bound(m, a, W):
    ts = np.linspace(0.0, a, 4001)
    F = W * np.log((1 + a) / (1 + ts)) + m * np.log(1 / (1 - ts * a))
    return F.min()


def lp_p4(m, a, W, J=720, nfine=40000):
    th_c = 2 * np.pi * (np.arange(J) + 0.5) / J
    zc = np.exp(1j * th_c)
    radii = [0.0, 0.3, 0.6, 0.8, 0.9, 0.95, 0.98, 1.0, 1.02, 1.05, 1.1, 1.3, 1.6, 2.0, 3.0, 6.0]
    pts = [0.0 + 0j]
    for r in radii[1:]:
        n = 180 if abs(r - 1) < 0.06 else 72
        th = 2 * np.pi * np.arange(n) / n
        pts.extend(r * np.exp(1j * th))
    # extra points clustered near the atom direction (arg a = 0)
    for r in [0.97, 0.99, 1.0, 1.01, 1.03]:
        th = np.linspace(-0.3, 0.3, 61)
        pts.extend(r * np.exp(1j * th))
    pts = np.array(pts)
    pts = pts[np.abs(pts - a) > 1e-9]
    K = len(pts)
    A_ub = np.zeros((J + 1, K + 1))
    A_ub[:J, :K] = np.log(np.abs(zc[:, None] - pts[None, :]))
    A_ub[:J, K] = -1.0
    b_ub = np.zeros(J + 1)
    b_ub[:J] = -m * np.log(np.abs(zc - a))
    A_ub[J, :K] = 1.0
    b_ub[J] = W
    cvec = np.zeros(K + 1)
    cvec[:K] = -np.log(np.abs(a - pts))
    cvec[K] = 1.0
    bounds = [(0, None)] * K + [(None, None)]
    res = linprog(cvec, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    w = res.x[:K]
    # make feasible on a fine grid (atoms on the circle only lower the potential there)
    thf = 2 * np.pi * np.arange(nfine) / nfine + 1e-7
    zf = np.exp(1j * thf)
    pot = np.log(np.abs(zf[:, None] - pts[None, w > 1e-12])) @ w[w > 1e-12] + m * np.log(np.abs(zf - a))
    M_true = pot.max()
    val = np.log(np.abs(a - pts[w > 1e-12])) @ w[w > 1e-12] - M_true
    return val, w.sum()


def part_b():
    print("Part B (P4): LP value (a feasible configuration) vs claimed bound and duality bound")
    print("   m      a      W    LP value   claimed min{b1,b2}   duality min_t F   OK")
    for W_mode in ["one", "one_minus_m"]:
        for m in [0.05, 0.2, 0.5, 1.0]:
            for a in [0.0, 0.5, 0.9, 0.97, 0.99, 0.999]:
                W = 1.0 if W_mode == "one" else 1.0 - m
                if W <= 0:
                    continue
                val, mass = lp_p4(m, a, W)
                b1 = m * np.log(1 / (1 - a * a))
                b2 = m * np.log(np.e / m)
                claimed = min(b1, b2)
                dual = duality_bound(m, a, W)
                ok = val <= claimed + 1e-9 and val <= dual + 1e-6
                print(f"  {m:4.2f}  {a:6.3f}  {W:4.2f}  {val:9.5f}   {claimed:12.5f}       {dual:12.5f}   {ok}")


if __name__ == "__main__":
    part_a()
    part_b()
