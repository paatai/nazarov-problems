"""N1: uncentered BALL maximal function of f = 1_{B(0,1)} in R^n.

{M 1_B > t} = B(0, R_t) with R_t = sup{a + r : |B(a e1, r) ∩ B(0,1)| > t |B(a e1, r)|}  (constructor_A §6.1),
so ||M 1_B||_p^p / |B| = int_0^1 p t^{p-1} R_t^n dt.  We compute R_t exactly (bisection in a, golden search in r)
and integrate in L = -log t.  Output: ball_indicator.json.
Usage: python ball_indicator.py
"""
import json, math, sys
import numpy as np
from scipy.optimize import minimize_scalar
from ball_common import lens_frac


def a_max(n, r, t):
    """largest a >= 0 with lens_frac(n,a,r,1) >= t (density nonincreasing in a); None if none."""
    if lens_frac(n, 0.0, r) < t:
        return None
    lo, hi = 0.0, r + 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if lens_frac(n, mid, r) >= t:
            lo = mid
        else:
            hi = mid
    return lo


def R_of_t(n, t):
    rmax = t ** (-1.0 / n)                      # density <= r^{-n} for r >= 1
    rmin = 1e-3 if n <= 20 else 0.15             # small r only give a + r ~ 1 < R_t
    rs = np.concatenate([np.linspace(rmin, 1.0, 60), np.linspace(1.0, rmax, 60)])
    best, rbest = 1.0, None
    for r in rs:
        a = a_max(n, r, t)
        if a is not None and a + r > best:
            best, rbest = a + r, r
    if rbest is None:
        return 1.0, None
    lo, hi = max(1e-4, rbest * 0.8), min(rmax, rbest * 1.25 + 1e-3)
    f = lambda r: -((a_max(n, r, t) or -1e9) + r)
    res = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-10})
    return max(best, -res.fun), float(res.x)


def ratio(n, ps, nL=160):
    Lmax = 40.0 + 2.0 * n * math.log(2)          # beyond this the tail is negligible for p >= 1.1
    Ls = np.concatenate([np.linspace(0, 6, nL // 2), np.linspace(6, Lmax, nL // 2)[1:]])
    logR = []
    for L in Ls:
        t = math.exp(-L) if L > 0 else 1 - 1e-12
        R, _ = R_of_t(n, t)
        logR.append(math.log(R))
    logR = np.array(logR)
    out = {}
    for p in ps:
        # int_0^1 p t^{p-1} R_t^n dt = int_0^inf p e^{-pL} R^n dL
        g = np.exp(math.log(p) - p * Ls + n * logR)
        out[str(p)] = float(np.trapezoid(g, Ls))
    return out, Ls.tolist(), logR.tolist()


if __name__ == "__main__":
    ps = [1.5, 2.0, 4.0]
    res = []
    ns = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 5, 10, 20, 40, 80, 160, 320]
    for n in ns:
        r, Ls, logR = ratio(n, ps)
        idx = [int(np.argmin(np.abs(np.array(Ls) - L))) for L in (math.log(2), math.log(10))]
        row = {"n": n, "ratio_p": r,
               "R_half": math.exp(logR[idx[0]]), "R_tenth": math.exp(logR[idx[1]]),
               "lower_bound_2^(n/2-p)": {str(p): 2 ** (n / 2 - p) for p in ps}}
        res.append(row)
        print(json.dumps(row), flush=True)
        json.dump(res, open("ball_indicator.json", "w"), indent=1)
