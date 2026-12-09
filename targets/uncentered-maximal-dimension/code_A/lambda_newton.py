"""N5 (question (b)): balls, n >= 3, p > n/(n-2), f = min(1, |x|^{2-n}).

kappa_n(lam) = sup over balls B with x in lam*B of avg_B |y|^{2-n} / |x|^{2-n}
             = max( max_{lam <= v <= 1+lam} v^{n-2} (n - (n-2)(v-lam)^2)/2 ,  max_{0<v<=lam} n v^{n-2}/2 )
(constructor_A §7).  Then M_lam f <= kappa_n(lam) f pointwise, so eps*(n,p,lam) <= kappa_n(lam) - 1 for p > n/(n-2).
We also compute the exact ratio ||M_lam f||_p / ||f||_p for n = 3 (radial quadrature), to see how close it is to kappa.
Output: lambda_newton.json.
"""
import json, math
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad


def kappa(n, lam):
    vs = np.linspace(lam, 1 + lam, 200001)
    k1 = np.max(vs ** (n - 2) * (n - (n - 2) * (vs - lam) ** 2) / 2)
    k2 = n * lam ** (n - 2) / 2
    return float(max(k1, k2))


def g(n, a, r):
    """avg over B(c,r) of |y - z|^{2-n}, a = |c - z|."""
    return a ** (2 - n) if a >= r else r ** (2 - n) * (n - (n - 2) * a * a / (r * r)) / 2


def avg_f3(c, r):
    """n = 3: avg over B(c e1, r) of min(1, 1/|y|) = mean over z in S^2 of g(|c e1 - z|, r); cos uniform on [-1,1]."""
    h = lambda u: g(3, math.sqrt(max(c * c + 1 - 2 * c * u, 1e-300)), r)
    pts = sorted({-1.0, 1.0} | ({min(1, max(-1, (c * c + 1 - r * r) / (2 * c)))} if c > 0 else set()))
    return 0.5 * sum(quad(h, pts[i], pts[i + 1], limit=200)[0] for i in range(len(pts) - 1))


def M_lam_f3(rho, lam):
    if rho <= 1:
        return 1.0
    fun = lambda lr: -avg_f3(max(rho - lam * math.exp(lr), 0.0), math.exp(lr))
    lrs = np.linspace(math.log(rho) - 4, math.log(rho) + 3, 60)
    vals = [fun(x) for x in lrs]
    i = int(np.argmin(vals))
    res = minimize_scalar(fun, bounds=(lrs[max(i - 1, 0)], lrs[min(i + 1, 59)]), method="bounded")
    return max(-res.fun, -vals[i], 1.0 / rho)


if __name__ == "__main__":
    out = {"kappa": {}, "n3_ratio": {}}
    for n in [3, 4, 5, 10, 20]:
        out["kappa"][n] = {str(l): kappa(n, l) for l in [0.0, 0.01, 0.03, 0.1, 0.3, 1.0]}
        out["kappa"][n]["(1+lam)^n at 0.1"] = 1.1 ** n
        print(n, out["kappa"][n], flush=True)
    rhos = np.exp(np.linspace(0, math.log(400), 50))
    for lam in [0.03, 0.1, 0.3]:
        Mr = np.array([M_lam_f3(r, lam) for r in rhos])
        ratio_pt = Mr * rhos                                   # M f / f for rho >= 1
        row = {"sup_Mf_over_f_on_grid": float(ratio_pt.max()), "kappa_3": kappa(3, lam)}
        for p in [3.5, 4.0, 6.0]:
            # ||M f||_p^p = int_0^1 rho^2 + int_1^inf M^p rho^2 (tail beyond 400 with M ~ kappa/rho)
            tail = kappa(3, lam) ** p * 400 ** (3 - p) / (p - 3)
            num = 1 / 3 + np.trapezoid(Mr ** p * rhos ** 2, rhos) + tail
            den = 1 / 3 + 1 / (p - 3)
            row[f"eps_upper_p{p}"] = float((num / den) ** (1 / p) - 1)
        row["known_(1+lam)^3-1"] = (1 + lam) ** 3 - 1
        out["n3_ratio"][str(lam)] = row
        print(lam, row, flush=True)
    json.dump(out, open("lambda_newton.json", "w"), indent=1)
