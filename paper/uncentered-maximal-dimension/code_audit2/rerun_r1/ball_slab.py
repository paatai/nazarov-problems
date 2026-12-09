"""N2: uncentered BALL maximal function of a slab f = 1_{|x_1| <= 1/2} (per unit cross-section).

For f_R = 1_{[-1/2,1/2]} x 1_{B'(0,R)} one has ||M f_R||_p^p / ||f_R||_p^p -> int_0^1 p t^{p-1} 2 R_t dt as R -> oo, where
R_t = sup{c + r : P(c + r V in [-1/2, 1/2]) > t},  V = first coordinate of a uniform point of B^n
(constructor_A §6.2).  For comparison, the cube basis gives exactly (p+1)/(p-1) in every dimension (1D maximal function).
Output: ball_slab.json.
"""
import json, math, sys
import numpy as np
from scipy.optimize import minimize_scalar
from ball_common import V1_cdf


def mass(n, c, r):
    lo, hi = (-0.5 - c) / r, (0.5 - c) / r
    return float(V1_cdf(n, min(hi, 1.0)) - V1_cdf(n, max(lo, -1.0))) if hi > -1 and lo < 1 else 0.0


def c_max(n, r, t):
    if mass(n, 0.0, r) < t:
        return None
    lo, hi = 0.0, r + 0.5
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if mass(n, mid, r) >= t:
            lo = mid
        else:
            hi = mid
    return lo


def R_of_t(n, t):
    # mass <= P(|V| <= 1/(2r)) -> r <= r_hi where this is ~ t
    r_hi = 1.0
    while mass(n, 0.0, r_hi) >= t:
        r_hi *= 2.0
    rs = np.linspace(1e-3, r_hi, 120)
    best, rb = 0.5, None
    for r in rs:
        c = c_max(n, r, t)
        if c is not None and c + r > best:
            best, rb = c + r, r
    if rb is None:
        return 0.5
    f = lambda r: -((c_max(n, r, t) if c_max(n, r, t) is not None else -1e9) + r)
    res = minimize_scalar(f, bounds=(max(1e-4, rb - r_hi / 119), min(r_hi, rb + r_hi / 119)), method="bounded",
                          options={"xatol": 1e-9})
    return max(best, -res.fun)


def ratio(n, ps):
    # near t = 1 (L = 0) R_t rises like 1/sqrt(log(1/L)): log-refined grid there
    Ls = np.concatenate([[0.0], np.logspace(-10, math.log10(0.5), 60), np.linspace(0.5, 5, 60)[1:],
                         np.linspace(5, 30, 80)[1:]])
    R = np.array([R_of_t(n, math.exp(-L) if L > 0 else 1 - 1e-12) for L in Ls])
    return {str(p): float(np.trapezoid(p * np.exp(-p * Ls) * 2 * R, Ls)) for p in ps}, R


def C_of_p(p):
    """lim ratio^p / sqrt(n+2) = int_0^1 p t^{p-1} / z_t dt, z_t = Phi^{-1}((1+t)/2)  (constructor_A §6.2)."""
    from scipy.stats import norm
    from scipy.integrate import quad
    f = lambda z: p * (2 * norm.cdf(z) - 1) ** (p - 1) * 2 * norm.pdf(z) / z
    return quad(f, 0, 1, limit=400)[0] + quad(f, 1, 40, limit=400)[0]


if __name__ == "__main__":
    ps = [1.5, 2.0, 4.0]
    C_P = {str(p): C_of_p(p) for p in ps}
    res = []
    ns = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 5, 10, 20, 50, 100, 200, 400, 800]
    for n in ns:
        r, R = ratio(n, ps)
        row = {"n": n, "ratio_p": r, "ratio_p_over_sqrt_n_plus_2": {k: v / math.sqrt(n + 2) for k, v in r.items()},
               "asymptotic_constant_C_p": C_P,
               "cube_basis_exact": {str(p): (p + 1) / (p - 1) for p in ps}}
        res.append(row)
        print(json.dumps(row), flush=True)
        json.dump(res, open("ball_slab.json", "w"), indent=1)
