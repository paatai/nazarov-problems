"""Search for POSITIVE nonconstant solutions: psi = exp(f), deflated Gauss-Newton/LM in f.

Unknown f (Chebyshev coefficients, n of them); residual R_i = log psi(t_i) - log(U W)(1 - t_i) is only
defined while U, W > 0, so we use the multiplicative residual R_i = psi(t_i) / (U W)(1-t_i) - 1
when U W > 0, and a large penalty otherwise.  The ball f = 0 is deflated.  Every start ends either
at the ball, at a non-converged local minimum of |R| (recorded), or at a positive solution.
"""
import json
import os
import sys

import numpy as np
from numpy.polynomial import chebyshev as C

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from newton_search import Disc  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def run(n=40, starts=300, seed=7):
    rng = np.random.default_rng(seed)
    D = Disc(n=n)
    k = np.arange(4 * n)
    tq = 0.5 * (1 - np.cos(np.pi * (k + 0.5) / (4 * n)))
    Vq = C.chebvander(2 * tq - 1, n - 1)
    # value <-> coefficient maps on collocation points
    Vt = D.Vt
    Vt_inv = np.linalg.inv(Vt)

    def resid(fv):
        psi_v = np.exp(fv)                       # values at collocation points t_i
        c = Vt_inv @ psi_v                       # Chebyshev coefficients of the interpolant of psi
        W = D.MW @ c; U = D.MU @ c
        UW = U * W
        if np.any(UW <= 0):
            return None, None
        return np.log(psi_v) - np.log(UW), (psi_v, c, W, U, UW)

    def jac(fv, aux):
        psi_v, c, W, U, UW = aux
        dc = Vt_inv * psi_v[None, :]             # d c / d f
        dW = D.MW @ dc; dU = D.MU @ dc
        return np.eye(n) - (dW / W[:, None] + dU / U[:, None])

    out = {"n": n, "starts": starts, "ball": 0, "positive_nonconstant": [], "stuck": []}
    for i in range(starts):
        amp = [0.3, 0.7, 1.2, 2.0][i % 4]
        deg = 1 + (i // 4) % 7
        a = rng.normal(0, amp, deg + 1)
        fv = C.chebval(2 * D.t - 1, a)
        r, aux = resid(fv)
        if r is None:
            continue
        mu = 1e-3
        for it in range(200):
            nr = np.linalg.norm(r, np.inf)
            if nr < 1e-11:
                break
            Jm = jac(fv, aux)
            while True:
                A = Jm.T @ Jm + mu * np.eye(n)
                d = np.linalg.solve(A, -Jm.T @ r)
                r2, aux2 = resid(fv + d)
                if r2 is not None and np.linalg.norm(r2) < np.linalg.norm(r):
                    fv, r, aux = fv + d, r2, aux2
                    mu = max(mu / 3, 1e-12)
                    break
                mu *= 4
                if mu > 1e8:
                    break
            if mu > 1e8:
                break
        nr = np.linalg.norm(r, np.inf)
        psi_v = np.exp(fv)
        if nr < 1e-9:
            if np.max(np.abs(psi_v - 1)) < 1e-7:
                out["ball"] += 1
            else:
                out["positive_nonconstant"].append({"start": a.tolist(), "psi_min": float(psi_v.min()),
                                                    "psi_max": float(psi_v.max()), "res": float(nr)})
        else:
            out["stuck"].append({"res_inf": float(nr), "psi_min": float(psi_v.min()),
                                 "psi_max": float(psi_v.max())})
    st = out["stuck"]
    out["n_stuck"] = len(st)
    out["stuck_min_residual"] = float(min([s["res_inf"] for s in st])) if st else None
    out["stuck"] = sorted(st, key=lambda s: s["res_inf"])[:10]
    return out


if __name__ == "__main__":
    res = run(n=int(sys.argv[1]) if len(sys.argv) > 1 else 40,
              starts=int(sys.argv[2]) if len(sys.argv) > 2 else 300)
    with open(os.path.join(HERE, "positive_search.json"), "w") as f:
        json.dump(res, f, indent=1)
    print({k: v for k, v in res.items() if k not in ("stuck",)})
    print("lowest stuck:", res["stuck"][:5])
