"""Are the two pointwise consequences of the equation enough to force psi = const?

Every positive solution of psi(1-s) = U(s) W(s) satisfies, with T f(t) = (A f)(1-t) (A = arcsine average,
T = normalised Funk transform on zonal functions) and l = log psi:
   (i)  l >= 2 T l              (Jensen for log, applied to U and W separately)
   (ii) exp(l/2) <= T exp(l)    (AM-GM: U W <= ((U+W)/2)^2)
Near constants (i)+(ii) force l = const to every order.  Here we search numerically for nonconstant
zonal l satisfying (i) and (ii) on a fine grid (SLSQP, maximise the oscillation of l).
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.optimize import minimize
from scipy.special import roots_jacobi

HERE = os.path.dirname(os.path.abspath(__file__))
xa, wa = roots_jacobi(120, -0.5, -0.5)
XA = 0.5 * (1 + xa); WA = wa / np.pi          # arcsine probability weights on [0,1]
tg = np.linspace(0, 1, 161)
s = 1 - tg


def setup(n):
    V = C.chebvander(2 * tg - 1, n - 1)
    # (A f)(s_i) = sum_q WA_q f(s_i XA_q)
    VA = np.einsum('q,iqk->ik', WA, C.chebvander(2 * s[:, None] * XA[None, :] - 1, n - 1))
    return V, VA


def run(n=14, starts=40, seed=3):
    rng = np.random.default_rng(seed)
    V, VA = setup(n)
    pts = s[:, None] * XA[None, :]
    best = None
    out = []
    for i in range(starts):
        c0 = rng.normal(0, 0.5, n); c0[0] = -0.3

        def cons_i(c):
            return V @ c - 2 * (VA @ c)

        def cons_ii(c):
            l = V @ c
            Ael = np.array([np.dot(WA, np.exp(C.chebval(2 * p - 1, c))) for p in pts])
            return Ael - np.exp(l / 2)

        def obj(c):
            l = V @ c
            return -(l.max() - l.min())

        res = minimize(obj, c0, method='SLSQP',
                       constraints=[{'type': 'ineq', 'fun': cons_i}, {'type': 'ineq', 'fun': cons_ii},
                                    {'type': 'ineq', 'fun': lambda c: 4 - np.abs(V @ c)}],
                       options={'maxiter': 400, 'ftol': 1e-10})
        c = res.x
        v1 = cons_i(c).min(); v2 = cons_ii(c).min()
        osc = -obj(c)
        rec = {"start": i, "success": bool(res.success), "osc_l": float(osc),
               "min_cons_i": float(v1), "min_cons_ii": float(v2)}
        out.append(rec)
        if v1 > -1e-7 and v2 > -1e-7 and (best is None or osc > best["osc_l"]):
            best = dict(rec); best["coef"] = c.tolist()
            best["l_on_grid"] = [[float(t), float(x)] for t, x in zip(tg[::10], (V @ c)[::10])]
    return {"n": n, "runs": out, "best_feasible": best}


if __name__ == "__main__":
    r = run()
    with open(os.path.join(HERE, "jensen_pair.json"), "w") as f:
        json.dump(r, f, indent=1)
    b = r["best_feasible"]
    print("best feasible oscillation of log psi:", None if b is None else b["osc_l"])
    if b:
        print(b["l_on_grid"])
        print("min constraint values", b["min_cons_i"], b["min_cons_ii"])
