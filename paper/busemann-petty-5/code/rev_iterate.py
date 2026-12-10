"""[numerical] Iterate the normalised polar-intersection map  K -> N((IK)^o)  on convex bodies of revolution in R^n.

Fixed points (up to the normalisation N = diag(1/a,..,1/a,1/b)) are exactly the BP5 solutions of revolution.
We record, per iterate, the BP5 residual max|hA/mean - 1| and the distance max|rho - 1| to the ball.
"""
import json
import sys
import numpy as np
from rev_tools import (RevBody, ellipse, superellipse, cylinder, double_cone, polar_intersection, normalise,
                       bp5_residual, jacobi_rule, is_convex)

N = 4001
alphas = np.linspace(0, np.pi / 2, 361)


def bumpy(eps, k, N=N):
    """Convex perturbation of the ball: rho = 1 + eps cos(2 k psi) (convex for small eps)."""
    psi = np.linspace(0, np.pi / 2, N)
    return RevBody(1 + eps * np.cos(2 * k * psi))


def random_convex(seed, N=N):
    """Random convex body of revolution: intersection of random symmetric slabs/cones in the meridian plane + a superellipse."""
    rng = np.random.default_rng(seed)
    psi = np.linspace(0, np.pi / 2, N)
    p = rng.uniform(1.2, 6)
    rho = (np.abs(np.sin(psi)) ** p + np.abs(np.cos(psi)) ** p) ** (-1 / p)
    for _ in range(rng.integers(1, 5)):  # cut by lines r sin(a)+z cos(a) <= c (meridian half-planes, symmetric)
        a = rng.uniform(0, np.pi / 2)
        c = rng.uniform(0.75, 1.0) * np.max(rho * np.cos(psi - a))
        with np.errstate(divide='ignore', invalid='ignore'):
            lim = np.where(np.cos(psi - a) > 1e-12, c / np.cos(psi - a), np.inf)
        rho = np.minimum(rho, lim)
    return RevBody(rho)


def run(body, n, iters=40, rule=None):
    hist = []
    K = normalise(body)
    for it in range(iters + 1):
        res, h, A = bp5_residual(K, n, alphas, rule)
        conv, mc = is_convex(K)
        hist.append(dict(it=it, res=float(np.max(np.abs(res))), dist=float(np.max(np.abs(K.rho - 1))), convex=bool(conv)))
        if it < iters:
            K = normalise(polar_intersection(K, n, rule=rule))
    return hist, K


if __name__ == "__main__":
    dims = [float(a) for a in sys.argv[1:]] or [3.0, 4.0]
    starts = {
        "cylinder": cylinder(N=N), "cylinder_tall(1x3)": cylinder(1, 3, N=N), "double_cone": double_cone(N=N),
        "superellipse_p1.2": superellipse(1.2, N=N), "superellipse_p1.5": superellipse(1.5, N=N),
        "superellipse_p3": superellipse(3, N=N), "superellipse_p8": superellipse(8, N=N),
        "bumpy_eps0.05_k2": bumpy(0.05, 2), "bumpy_eps0.03_k3": bumpy(0.03, 3),
    }
    for s in range(6):
        starts[f"random_{s}"] = random_convex(s)
    results = {}
    for n in dims:
        rule = jacobi_rule(n, 300)
        for name, body in starts.items():
            hist, K = run(body, n, rule=rule)
            results[f"n={n} {name}"] = dict(first=hist[0], after5=hist[5], last=hist[-1],
                                            res_trace=[round(hh['res'], 8) for hh in hist[::5]])
            print(f"n={n} {name:22s} res0={hist[0]['res']:.3e} dist0={hist[0]['dist']:.3f} -> "
                  f"res{hist[-1]['it']}={hist[-1]['res']:.3e} dist={hist[-1]['dist']:.2e} convex={hist[-1]['convex']}",
                  flush=True)
    tag = "_".join(str(d) for d in dims)
    json.dump(results, open(f"rev_iterate_{tag}.json", "w"), indent=1)
