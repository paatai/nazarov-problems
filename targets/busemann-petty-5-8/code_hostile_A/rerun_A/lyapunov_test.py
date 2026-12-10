"""[numerical] Candidate Lyapunov functionals for K -> IK (equivalently K -> (IK)^o) on convex bodies of revolution.

(a) Santalo functional Psi(K) = vol(K) vol(K^o) / vol(B)^2  (<= 1, = 1 iff ellipsoid). Test: Psi(IK) >= Psi(K)?
(b) d_rev(K) = min_lambda max rho / min rho of diag(1,..,1,lambda) K  (upper bound for the Banach-Mazur distance to B).
    Test: d_rev(IK) <= d_rev(K)?  Expected to FAIL for a thin equatorial band perturbation (linear heuristic in constructor_A.md).
"""
import json
import numpy as np
from scipy.optimize import minimize_scalar
from rev_tools import RevBody, section_function, jacobi_rule, ellipse, superellipse, cylinder, double_cone
from rev_iterate import random_convex, bumpy

N = 4001


def vol_ratio_terms(body, n):
    psi = body.psi
    w = np.sin(psi) ** (n - 2)
    vK = np.trapezoid(body.rho ** n * w, psi)
    h = body.support(psi)
    vKo = np.trapezoid(h ** (-n) * w, psi)
    vB = np.trapezoid(w, psi)
    return vK * vKo / vB ** 2


def IK(body, n, rule):
    beta = np.linspace(0, np.pi / 2, N)
    return RevBody(section_function(body, n, np.sin(beta), rule))


def scaled(body, lam):
    r, z = body.boundary()
    z2 = z * lam
    ang = np.arctan2(r, z2)
    rad = np.hypot(r, z2)
    o = np.argsort(ang)
    return np.interp(body.psi, ang[o], rad[o])


def d_rev(body):
    f = lambda t: (lambda rr: rr.max() / rr.min())(scaled(body, np.exp(t)))
    grid = np.linspace(-3, 3, 121)
    vals = [f(t) for t in grid]
    t0 = grid[int(np.argmin(vals))]
    r = minimize_scalar(f, bounds=(t0 - 0.06, t0 + 0.06), method='bounded', options={'xatol': 1e-7})
    return float(r.fun)


def band(eps, w):
    psi = np.linspace(0, np.pi / 2, N)
    return RevBody(1 + eps * np.exp(-(np.cos(psi) / w) ** 2))


if __name__ == "__main__":
    out = {}
    for n in [3.0, 4.0]:
        rule = jacobi_rule(n, 300)
        starts = {"cylinder": cylinder(N=N), "double_cone": double_cone(N=N), "superellipse_p1.2": superellipse(1.2, N=N),
                  "superellipse_p3": superellipse(3, N=N), "superellipse_p8": superellipse(8, N=N),
                  "bumpy_eps0.05_k2": bumpy(0.05, 2), "band_eps2e-4_w0.08": band(2e-4, 0.08),
                  "band_eps1e-3_w0.15": band(1e-3, 0.15)}
        for s in range(8):
            starts[f"random_{s}"] = random_convex(s)
        for name, K in starts.items():
            L = IK(K, n, rule)
            pk, pl = vol_ratio_terms(K, n), vol_ratio_terms(L, n)
            dk, dl = d_rev(K), d_rev(L)
            out[f"n={n} {name}"] = dict(Psi_K=pk, Psi_IK=pl, d_K=dk, d_IK=dl)
            print(f"n={n} {name:22s} Psi(K)={pk:.6f} Psi(IK)={pl:.6f} {'OK ' if pl >= pk else 'FAIL'}   "
                  f"d(K)-1={dk - 1:.3e} d(IK)-1={dl - 1:.3e} {'decr' if dl <= dk else 'INCR'}", flush=True)
    json.dump(out, open("lyapunov_test.json", "w"), indent=1)
