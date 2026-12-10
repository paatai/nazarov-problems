"""Check the per-ray share condition (S) on the boundary rays of the Knothe map mu_C -> mu.

(S) at x1: the function F(lam) = m0 + int_0^lam rho_{x1}, with m0 = s*w/(1-s) (w = int_0^1 rho_{x1}), is kappa-concave on
[0,1], i.e. rho' * F <= (1-kappa) * rho^2 (smooth case).  Equivalently M_max(x1) >= s*w/(1-s), where
M_max = inf over lam with rho'(lam) > 0 of [(1-kappa) rho^2/rho' - R(lam)].
Two families: (A) mu = Unif(0,1) x Exp(1) (kappa = 0), (B) uniform measure on the unit square (kappa = 1/2).
Evidence only.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid


def knothe_unif_exp(hfun, n=4001):
    x = np.linspace(0.0, 1.0, n)
    h = hfun(x)
    hp = np.gradient(h, x)
    s = np.trapezoid(np.exp(-h), x)
    T1p = np.exp(-h) / s
    T1 = cumulative_trapezoid(T1p, x, initial=0.0)
    D = T1 - x
    return x, h, hp, s, T1p, D


def knothe_square(hfun, n=4001):
    x = np.linspace(0.0, 1.0, n)
    h = hfun(x)
    hp = np.gradient(h, x)
    s = np.trapezoid(1.0 - h, x)
    T1p = (1.0 - h) / s
    T1 = cumulative_trapezoid(T1p, x, initial=0.0)
    D = T1 - x
    return x, h, hp, s, T1p, D


def ray_density(fam, h, hp, T1p, D, lam):
    # |det DPhi| = ((1-lam) + lam*T1')*h + D*(1-lam)*h'   (b = 0)
    J = ((1 - lam) + lam * T1p) * h + D * (1 - lam) * hp
    if fam == "exp":
        return np.exp(-(1 - lam) * h) * J
    return J


def check(fam, hfun, label, kappa, nlam=2001):
    if fam == "exp":
        x, h, hp, s, T1p, D = knothe_unif_exp(hfun)
    else:
        x, h, hp, s, T1p, D = knothe_square(hfun)
    lam = np.linspace(0.0, 1.0, nlam)
    worst = np.inf
    nfail = 0
    nmono = 0
    for i in range(0, len(x), 10):
        rho = ray_density(fam, h[i], hp[i], T1p[i], D[i], lam)
        if rho.min() <= 0:
            continue
        R = cumulative_trapezoid(rho, lam, initial=0.0)
        w = R[-1]
        m0 = s * w / (1 - s)
        rp = np.gradient(rho, lam)
        pos = rp > 1e-14
        if pos.any():
            Mmax = np.min((1 - kappa) * rho[pos] ** 2 / rp[pos] - R[pos])
        else:
            Mmax = np.inf
        ratio = Mmax / m0
        worst = min(worst, ratio)
        if ratio < 1:
            nfail += 1
        if np.all(np.diff(rho) >= -1e-15):
            nmono += 1
    tot = len(range(0, len(x), 10))
    print(f"{fam:6s} {label:26s} s={s:.4f}  rays with rho nondecreasing: {nmono}/{tot}  "
          f"(S) fails on {nfail}/{tot}  worst M_max/(s w/(1-s)) = {worst:.4f}")


if __name__ == "__main__":
    exp_shapes = {
        "0.3+1.2x": lambda x: 0.3 + 1.2 * x,
        "0.3+2|x-1/2|": lambda x: 0.3 + 2 * np.abs(x - 0.5),
        "1.4-4(x-1/2)^2": lambda x: 1.4 - 4 * (x - 0.5) ** 2,
        "0.1+2.5x (steep)": lambda x: 0.1 + 2.5 * x,
        "1+0.1x": lambda x: 1.0 + 0.1 * x,
        "1+0.5sin(2pi x)": lambda x: 1.0 + 0.5 * np.sin(2 * np.pi * x),
        "2.5-2x": lambda x: 2.5 - 2.0 * x,
    }
    for lab, f in exp_shapes.items():
        check("exp", f, lab, 0.0)
    sq_shapes = {
        "0.4+0.2x": lambda x: 0.4 + 0.2 * x,
        "0.2+0.6x": lambda x: 0.2 + 0.6 * x,
        "0.45+0.1x": lambda x: 0.45 + 0.1 * x,
        "0.3+0.3x": lambda x: 0.3 + 0.3 * x,
        "0.6-0.3x": lambda x: 0.6 - 0.3 * x,
        "0.5+0.45x": lambda x: 0.5 + 0.45 * x,
        "0.3+0.4|x-1/2|": lambda x: 0.3 + 0.4 * np.abs(x - 0.5),
    }
    for lab, f in sq_shapes.items():
        check("square", f, lab, 0.5)
