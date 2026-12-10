"""The sign-changing solution of psi(1-s) = U W found by newton_search.py, and deflated Newton.

(1) Refine the sign-changing solution at n = 40, 80, 160 and record the Chebyshev coefficient decay
    (geometric decay = analytic on a Bernstein ellipse), the values of psi, W, U, and sign changes.
(2) Deflated Newton (deflating psi = 0, psi = 1 and every solution found) from many random starts,
    to look for further solutions, in particular positive nonconstant ones.
"""
import json
import os
import sys

import numpy as np
from numpy.polynomial import chebyshev as C

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from newton_search import Disc, fit  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def refine(c, n):
    D = Disc(n=n, nq=max(160, 2 * n))
    c2 = np.zeros(n); m = min(n, len(c)); c2[:m] = c[:m]
    return D.newton(c2, maxit=60, tol=1e-12), D


def deflated_newton(D, c, known, p=2, shift=1.0, maxit=100, tol=1e-11):
    """Newton on G(c) = M(c) F(c),  M(c) = prod_k (1/||c-c_k||^p + shift)."""
    def M_and_grad(c):
        Mv, g = 1.0, np.zeros_like(c)
        facs = []
        for ck in known:
            d = c - ck; nd2 = d @ d
            f = nd2 ** (-p / 2) + shift
            df = -p * nd2 ** (-p / 2 - 1) * d
            facs.append((f, df))
        for f, _ in facs:
            Mv *= f
        for f, df in facs:
            g += (Mv / f) * df
        return Mv, g
    r, W, U = D.F(c)
    for it in range(maxit):
        nr = np.linalg.norm(r, np.inf)
        if nr < tol:
            return c, nr, True
        Mv, g = M_and_grad(c)
        Jm = D.J(c, W, U)
        JG = Mv * Jm + np.outer(r, g)
        try:
            d = np.linalg.solve(JG, -Mv * r)
        except np.linalg.LinAlgError:
            return c, nr, False
        lam = 1.0
        GN = np.linalg.norm(Mv * r)
        while lam > 1e-5:
            c2 = c + lam * d
            r2, W2, U2 = D.F(c2)
            M2, _ = M_and_grad(c2)
            if np.all(np.isfinite(r2)) and np.linalg.norm(M2 * r2) < (1 - 0.2 * lam) * GN:
                break
            lam *= 0.5
        else:
            return c, nr, False
        c, r, W, U = c2, r2, W2, U2
    return c, np.linalg.norm(r, np.inf), np.linalg.norm(r, np.inf) < tol


def main():
    out = {}
    D40 = Disc(n=40)
    rng = np.random.default_rng(1)
    # reproduce the start that gave the signed solution in newton_search (n=40, seed 1)
    a = np.array([0.9053558666731177, 0.4463745723640113])
    c0 = fit(40, lambda t: np.exp(C.chebval(2 * t - 1, a)))
    c, nr, it, ok = D40.newton(c0)
    assert ok, nr
    tt = np.linspace(0, 1, 2001)
    sols = {}
    for n in (40, 80, 160):
        (c, nr, it, ok), D = refine(c, n)
        vals = C.chebval(2 * tt - 1, c)
        # Bernstein-ellipse rate from coefficient decay in the middle range
        k = np.arange(n)
        sel = (k > 5) & (np.abs(c) > 1e-13)
        slope = np.polyfit(k[sel], np.log(np.abs(c[sel])), 1)[0] if sel.sum() > 3 else None
        sols[n] = c
        sc = np.where(np.diff(np.sign(vals)) != 0)[0]
        out[f"n={n}"] = {"converged": bool(ok), "residual": float(nr),
                         "psi(0)": float(vals[0]), "psi(1)": float(vals[-1]),
                         "psi(1)-psi(0)^2": float(vals[-1] - vals[0] ** 2),
                         "min": float(vals.min()), "argmin": float(tt[vals.argmin()]),
                         "sign_changes_at_t": [float(tt[i]) for i in sc],
                         "int_psi": float(np.trapezoid(vals, tt)),
                         "log|c_k| slope": slope,
                         "abs_coef_every_10": [float(abs(c[j])) for j in range(0, n, 10)]}
    # W and U along s for the n=160 solution
    D = Disc(n=160, nq=320)
    cs = sols[160]
    from scalar_eq import XW, WW, XU, WU
    psi = lambda t: C.chebval(2 * t - 1, cs)
    ss = np.linspace(0, 1, 41)
    Wv = np.array([np.dot(WW, psi(s * XW)) for s in ss])
    Uv = np.array([np.dot(WU, psi(s * XU)) for s in ss])
    out["W_on_grid"] = Wv.tolist(); out["U_on_grid"] = Uv.tolist(); out["s_grid"] = ss.tolist()
    out["residual_check_on_grid"] = float(np.max(np.abs(psi(1 - ss) - Uv * Wv)))
    out["diff_80_160"] = float(np.max(np.abs(C.chebval(2 * tt - 1, sols[80]) - C.chebval(2 * tt - 1, sols[160]))))
    out["profile_t_psi"] = [[float(x), float(psi(x))] for x in np.linspace(0, 1, 21)]

    # (2) deflation
    n = 48
    D = Disc(n=n)
    known = [np.zeros(n), np.eye(n)[0].copy()]
    cs48 = refine(sols[160], n)[0][0]
    known.append(cs48)
    found = []
    for i in range(400):
        amp = [0.3, 0.8, 1.5, 3.0][i % 4]
        deg = 1 + (i // 4) % 8
        a = rng.normal(0, amp, deg + 1)
        c0 = fit(n, lambda t: np.exp(C.chebval(2 * t - 1, a)))
        if i % 3 == 2:  # also signed starts
            c0 = fit(n, lambda t: C.chebval(2 * t - 1, a))
        c, nr, ok = deflated_newton(D, c0, known)
        if ok:
            vals = C.chebval(2 * tt - 1, c)
            (c2, nr2, it2, ok2), _ = refine(c, 2 * n)
            vals2 = C.chebval(2 * tt - 1, c2) if ok2 else None
            stable = bool(ok2 and np.max(np.abs(vals2 - vals)) < 1e-5 * max(1, np.max(np.abs(vals))))
            rec = {"start_index": i, "min": float(vals.min()), "max": float(vals.max()),
                   "psi(0)": float(vals[0]), "psi(1)": float(vals[-1]), "stable_in_n": stable,
                   "positive": bool(vals.min() > 0), "coef_tail": float(np.max(np.abs(c[-5:])))}
            found.append(rec)
            known.append(c)
    out["deflation"] = {"n": n, "starts": 400, "found": found}
    with open(os.path.join(HERE, "signed_solution.json"), "w") as f:
        json.dump(out, f, indent=1)
    for key in ("n=40", "n=80", "n=160"):
        print(key, {k: v for k, v in out[key].items() if k != "abs_coef_every_10"})
    print("diff_80_160", out["diff_80_160"], "grid residual", out["residual_check_on_grid"])
    print("profile", out["profile_t_psi"])
    print("deflation found", len(found))
    for r in found:
        print(r)


if __name__ == "__main__":
    main()
