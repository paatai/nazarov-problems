"""Independent search for positive nonconstant solutions of psi(1-s) = U(s) W(s) (Section 7.2).

Unknown l = log psi at M Chebyshev nodes (same discretization as signed_solutions_independent.py).
Residual in log form: r_i = l(1 - s_i) - log U(s_i) - log W(s_i); U, W > 0 automatically for psi > 0,
and psi = 0 is not a solution of the log form.  Levenberg-Marquardt from random starts
l0 = random polynomial (degree 1..6, several amplitudes, seeded).  A run counts as a solution if
max|r| < 1e-10 and the solution persists (Newton in psi) at M = 120.
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.optimize import least_squares

from signed_solutions_independent import Disc, transfer

HERE = os.path.dirname(os.path.abspath(__file__))


def run(nstarts=300, M=60, seed=11):
    D = Disc(M)
    D2 = Disc(120)
    rng = np.random.default_rng(seed)

    def res(l):
        psi = np.exp(l)
        W, U = D.AW @ psi, D.AU @ psi
        return D.Rev @ l - np.log(U) - np.log(W)

    def jac(l):
        psi = np.exp(l)
        W, U = D.AW @ psi, D.AU @ psi
        return D.Rev - (D.AU * psi[None, :]) / U[:, None] - (D.AW * psi[None, :]) / W[:, None]

    counts = {"ball": 0, "other_solution": 0, "stalled": 0}
    stalled_res, others = [], []
    for i in range(nstarts):
        deg = int(rng.integers(1, 7))
        amp = float(rng.choice([0.5, 1.0, 2.0, 3.0]))
        c = rng.normal(size=deg + 1) * amp / np.sqrt(deg + 1)
        l0 = C.chebval(2 * D.t - 1, c)
        sol = least_squares(res, l0, jac=jac, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        r = np.max(np.abs(sol.fun))
        l = sol.x
        if r < 1e-10:
            if np.max(np.abs(l)) < 1e-8:
                counts["ball"] += 1
            else:
                v2, nr2, ok2 = D2.newton(transfer(D, np.exp(l), D2))
                counts["other_solution"] += 1
                others.append({"res": float(r), "persists_M120": bool(ok2),
                               "psi_min": float(np.exp(l).min()), "psi_max": float(np.exp(l).max())})
        else:
            counts["stalled"] += 1
            stalled_res.append({"res_inf": float(r), "psi_min": float(np.exp(l).min()),
                                "psi_max": float(np.exp(l).max())})
    stalled_res.sort(key=lambda d: d["res_inf"])
    return {"M": M, "starts": nstarts, "counts": counts, "positive_nonconstant": others,
            "lowest_stalled": stalled_res[:5]}


if __name__ == "__main__":
    out = run()
    with open(os.path.join(HERE, "positive_search_independent.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(out["counts"])
    print("positive nonconstant:", out["positive_nonconstant"])
    print("lowest stalled:", out["lowest_stalled"])
