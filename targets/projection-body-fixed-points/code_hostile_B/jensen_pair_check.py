"""Check of Section 7.4 (the 'Jensen pair'): do the two pointwise consequences of Theorem 2.3,
   (i)  l >= 2 T l,      (ii) exp(l/2) <= T exp(l),     T f(t) = (2/pi) int_0^{pi/2} f((1-t) sin^2 phi) dphi,
force l = log psi to be constant?

1. The constructor's optimizer (Chebyshev coefficients in 2t-1, from code_B/jensen_pair.json) was
   constrained on a 161-point grid only.  Here (i), (ii) are evaluated on a fine grid with an
   independent quadrature for T, and the forced pole conditions are tested:
     order 0: l(1) = 2 l(0);  order 1: l'(1) + l'(0) = 0;
     order 2: (3/4) l''(0) <= l''(1) <= (3/4) l''(0) + (1/4) l'(0)^2.
2. A strictly feasible nonconstant example is then constructed: the order-0 and order-1 pole conditions
   are imposed exactly as linear equality constraints, (i), (ii) are imposed on a fine grid, and
   the result is verified on a much finer grid plus the order-2 conditions (strict).
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
xg, wg = leggauss(200)
PHI = (np.pi / 4) * (xg + 1)
WPHI = (np.pi / 4) * wg * (2 / np.pi)       # probability weights of the arcsine law in phi


def l_of(c, t):
    return C.chebval(2 * t - 1, c)


def T_of(f, t):
    pts = (1 - t)[:, None] * np.sin(PHI)[None, :] ** 2
    return (f(pts) * WPHI[None, :]).sum(axis=1)


def constraints(c, t):
    l = l_of(c, t)
    ci = l - 2 * T_of(lambda x: l_of(c, x), t)
    cii = T_of(lambda x: np.exp(l_of(c, x)), t) - np.exp(l / 2)
    return ci, cii


def pole_conditions(c):
    d1 = C.chebder(c) * 2
    d2 = C.chebder(c, 2) * 4
    l0, l1 = C.chebval(-1, c), C.chebval(1, c)
    p0, p1 = C.chebval(-1, d1), C.chebval(1, d1)
    q0, q1 = C.chebval(-1, d2), C.chebval(1, d2)
    return {"l(1)-2l(0)": float(l1 - 2 * l0), "l'(1)+l'(0)": float(p1 + p0),
            "l''(1)-(3/4)l''(0)  [must be >= 0]": float(q1 - 0.75 * q0),
            "(3/4)l''(0)+(1/4)l'(0)^2-l''(1)  [must be >= 0]": float(0.75 * q0 + 0.25 * p0 ** 2 - q1)}


def check_constructor():
    j = json.load(open(os.path.join(HERE, "..", "code_B", "jensen_pair.json")))
    c = np.array(j["best_feasible"]["coef"])
    out = {"osc_reported": j["best_feasible"]["osc_l"]}
    for N in (161, 2001, 20001):
        t = np.linspace(0, 1, N)
        ci, cii = constraints(c, t)
        out[f"grid{N}"] = {"min_i": float(ci.min()), "argmin_i": float(t[np.argmin(ci)]),
                           "min_ii": float(cii.min()), "argmin_ii": float(t[np.argmin(cii)])}
    tt = np.linspace(0, 1, 20001)
    ll = l_of(c, tt)
    out["oscillation_fine"] = float(ll.max() - ll.min())
    out["pole_conditions"] = pole_conditions(c)
    return out


def build_feasible(n=12, seed=5, osc_cap=3.0, margin=1e-6):
    """maximize the oscillation of l under (i), (ii) on a 401-grid, with exact pole conditions."""
    rng = np.random.default_rng(seed)
    tgrid = np.linspace(0, 1, 401)[:-1]                 # t = 1 is handled by the exact equalities
    d1 = lambda c: C.chebder(c) * 2

    def eq(c):
        return np.array([C.chebval(1, c) - 2 * C.chebval(-1, c),
                         C.chebval(1, d1(c)) + C.chebval(-1, d1(c))])

    def ineq(c):
        ci, cii = constraints(c, tgrid)
        return np.concatenate([ci - margin * (1 - tgrid) ** 3, cii - margin * (1 - tgrid) ** 3])

    def obj(c):
        l = l_of(c, tgrid)
        return -(l.max() - l.min())

    best = None
    for k in range(12):
        c0 = rng.normal(0, 0.3, n); c0[0] = -0.5
        res = minimize(obj, c0, method="SLSQP",
                       constraints=[{"type": "eq", "fun": eq}, {"type": "ineq", "fun": ineq},
                                    {"type": "ineq", "fun": lambda c: osc_cap - np.abs(l_of(c, tgrid))}],
                       options={"maxiter": 500, "ftol": 1e-12})
        c = res.x
        tt = np.linspace(0, 1, 100001)
        ci, cii = constraints(c, tt)
        pc = pole_conditions(c)
        ok = (ci[:-1].min() > 0 and cii[:-1].min() > 0 and abs(pc["l(1)-2l(0)"]) < 1e-12
              and abs(pc["l'(1)+l'(0)"]) < 1e-10 and pc["l''(1)-(3/4)l''(0)  [must be >= 0]"] > 0
              and pc["(3/4)l''(0)+(1/4)l'(0)^2-l''(1)  [must be >= 0]"] > 0)
        osc = float(l_of(c, tt).max() - l_of(c, tt).min())
        rec = {"start": k, "success": bool(res.success), "strictly_feasible_on_1e5_grid_and_pole": bool(ok),
               "oscillation": osc, "min_i_interior": float(ci[:-1].min()), "min_ii_interior": float(cii[:-1].min()),
               "pole_conditions": pc, "coef": c.tolist()}
        if ok and (best is None or osc > best["oscillation"]):
            best = rec
    return best


if __name__ == "__main__":
    out = {"constructor_example": check_constructor(), "own_feasible_example": build_feasible()}
    with open(os.path.join(HERE, "jensen_pair_check.json"), "w") as f:
        json.dump(out, f, indent=1)
    ce = out["constructor_example"]
    print("constructor example:", {k: v for k, v in ce.items()})
    be = out["own_feasible_example"]
    if be is None:
        print("no strictly feasible example found")
    else:
        print("own example: oscillation", be["oscillation"], "min_i", be["min_i_interior"], "min_ii",
              be["min_ii_interior"], "pole", be["pole_conditions"])
