"""Bernstein-ellipse parameter of S1, S2, S3 (Section 7.3 table) from the independent solver.

The three nonconstant solutions are recomputed with signed_solutions_independent.Disc (same seeded
search, stopped once three distinct solutions are found), refined to M = 160, and converted to
Chebyshev coefficients in x = 2t - 1. The decay rate rho is fitted to the running maximum
(envelope) of |c_k| over the range where the envelope exceeds 1e-11 * max|c_k|; rho is also
reported from M = 120 to show resolution stability.
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C

from signed_solutions_independent import Disc, transfer

HERE = os.path.dirname(os.path.abspath(__file__))


def find_three(D):
    rng = np.random.default_rng(2026)
    sols = []
    for _ in range(150):
        deg = rng.integers(1, 5)
        c = rng.normal(size=deg + 1) * rng.choice([0.5, 1.0, 2.0])
        v, nr, ok = D.newton(C.chebval(2 * D.t - 1, c))
        if not ok or np.max(np.abs(v - 1)) < 1e-8 or np.max(np.abs(v)) < 1e-8:
            continue
        if not any(np.max(np.abs(v - s)) < 1e-6 * max(1, np.max(np.abs(s))) for s in sols):
            sols.append(v)
        if len(sols) == 3:
            break
    return sols


def rho_fit(D, v):
    coef = C.chebfit(2 * D.t - 1, v, D.M - 1)
    a = np.abs(coef)
    env = np.maximum.accumulate(a[::-1])[::-1]
    k = np.arange(len(a))
    sel = (k >= 4) & (env > 1e-11 * a.max())
    slope = np.polyfit(k[sel], np.log(env[sel]), 1)[0]
    # same selection rule as the constructor's signed_solution.py (k > 5, |c_k| > 1e-13, plain fit)
    sel2 = (k > 5) & (a > 1e-13)
    slope2 = np.polyfit(k[sel2], np.log(a[sel2]), 1)[0]
    windows = {}
    for lo in range(5, int(k[sel].max()) - 9, 10):
        w = (k >= lo) & (k < lo + 10)
        windows[f"{lo}-{lo + 9}"] = float(np.exp(-np.polyfit(k[w], np.log(env[w]), 1)[0]))
    return {"rho_envelope": float(np.exp(-slope)), "rho_constructor_rule": float(np.exp(-slope2)),
            "rho_windows": windows, "fit_up_to_k": int(k[sel].max()), "first_coeffs": [float(x) for x in a[:6]]}


def constructor_s2_rate():
    path = os.path.join(HERE, "..", "code_B", "second_signed.json")
    d = json.load(open(path))
    out = {}
    for key, rec in d.items():
        if key.startswith("n="):
            a = np.array(rec["abs_coef"])
            k = np.arange(len(a))
            sel = (k > 5) & (a > 1e-13)
            out[key] = float(np.exp(-np.polyfit(k[sel], np.log(a[sel]), 1)[0]))
    return out


def main():
    D80 = Disc(80)
    sols = find_three(D80)
    out = []
    for v in sols:
        rec = {"psi(0)": float(v[0])}
        prev, Dprev = v, D80
        for M in (120, 160):
            DM = Disc(M)
            vM, nr, ok = DM.newton(transfer(Dprev, prev, DM))
            rec[f"M={M}"] = {"converged": bool(ok), **rho_fit(DM, vM)}
            prev, Dprev = vM, DM
        rec["psi(0)"] = float(prev[0])
        out.append(rec)
    return {"solutions": out, "constructor_S2_coefficients_refit": constructor_s2_rate()}


if __name__ == "__main__":
    res = main()
    with open(os.path.join(HERE, "bernstein_rho.json"), "w") as f:
        json.dump(res, f, indent=1)
    for r in res["solutions"]:
        m = r["M=160"]
        print("psi(0) = %.9f" % r["psi(0)"], " envelope rho M=120/160: %.4f / %.4f" % (
            r["M=120"]["rho_envelope"], m["rho_envelope"]), " constructor-rule rho: %.4f" % m["rho_constructor_rule"])
        print("   windows:", {k: round(v, 3) for k, v in m["rho_windows"].items()})
    print("constructor S2 stored coefficients, same rule:", res["constructor_S2_coefficients_refit"])
