"""Exact second variation of log F, F(mu) = |Z(mu)| / <C mu, mu>^{3/2}, at the ball (Section 8).

mu = (1 + eps P_k(v3)) sigma.  The cosine transform acts diagonally, so h = 2 pi + eps lambda_k P_k(cos t)
exactly, with lambda_k = 2 pi int_{-1}^{1} |x| P_k(x) dx computed in exact arithmetic.
V(eps) = (1/3) int h (h + h_tt)(h + h_t cot t) dsigma  (principal radii of a zonal support function)
Q(eps) = int h g dsigma.  Both are polynomials in eps; the eps^2 coefficient of log V - (3/2) log Q is
computed exactly and compared with the closed form
  coef_k = (3 lambda_k / (16 pi^3)) [lambda_k (1 - k(k+1)/2) - pi] * 4 pi / (2k+1)
and with the values printed in the constructor's text and JSON.
Also: lambda_k by the constructor's 400-node Gauss-Legendre rule across the kink of |x| (to locate
the source of the discrepancy), and finite-difference coefficients computed with the exact lambda_k.
"""
import json
import os

import numpy as np
import sympy as sp
from numpy.polynomial import legendre as L

HERE = os.path.dirname(os.path.abspath(__file__))
x, z, eps = sp.symbols("x z eps", real=True)


def lam_exact(k):
    return sp.nsimplify(2 * sp.pi * 2 * sp.integrate(x * sp.legendre(k, x), (x, 0, 1)))


def exact_coef(k):
    lk = lam_exact(k)
    P = sp.legendre(k, z)
    h = 2 * sp.pi + eps * lk * P
    # zonal radii in z = cos t:  h + h_t cot t = h - z h_z ;  h + h_tt = h + (1 - z^2) h_zz - z h_z
    r_rot = h - z * sp.diff(h, z)
    r_mer = h + (1 - z ** 2) * sp.diff(h, z, 2) - z * sp.diff(h, z)
    V = sp.Rational(1, 3) * 2 * sp.pi * sp.integrate(sp.expand(h * r_rot * r_mer), (z, -1, 1))
    Q = 2 * sp.pi * sp.integrate(sp.expand(h * (1 + eps * P)), (z, -1, 1))
    logF = sp.log(V) - sp.Rational(3, 2) * sp.log(Q)
    c2 = sp.simplify(sp.diff(logF, eps, 2).subs(eps, 0) / 2)
    formula = sp.simplify((3 * lk / (16 * sp.pi ** 3)) * (lk * (1 - sp.Rational(k * (k + 1), 2)) - sp.pi)
                          * 4 * sp.pi / (2 * k + 1))
    V0 = sp.simplify(V.subs(eps, 0))
    return lk, c2, formula, V0, sp.simplify(Q.subs(eps, 0)), sp.lambdify(eps, logF, "mpmath")


def lam_gl400(k):
    t, w = L.leggauss(400)
    return 2 * np.pi * np.sum(w * np.abs(t) * L.legval(t, np.eye(k + 1)[k]))


if __name__ == "__main__":
    import mpmath as mp
    mp.mp.dps = 40
    text_values = {2: -0.15000, 4: 0.0017363, 6: -0.0029293}
    json_B = json.load(open(os.path.join(HERE, "..", "code_B", "saddle_check.json")))
    out = {}
    for k in (2, 4, 6):
        lk, c2, formula, V0, Q0, logF = exact_coef(k)
        fd = []
        for e in ("0.02", "0.01", "0.005"):
            e = mp.mpf(e)
            fd.append(float((logF(e) + logF(-e) - 2 * logF(0)) / (2 * e ** 2)))
        jk = json_B[f"k={k}"]
        out[f"k={k}"] = {
            "lambda_exact": str(lk), "lambda_exact_float": float(lk), "lambda_GL400": lam_gl400(k),
            "lambda_GL400_rel_err": float((lam_gl400(k) - float(lk)) / float(lk)),
            "coef_exact": str(c2), "coef_exact_float": float(c2), "closed_form": str(formula),
            "V0": str(V0), "Q0": str(Q0),
            "second_differences_exact_lambda": fd,
            "constructor_text_value": text_values[k],
            "constructor_json_predicted": jk["predicted_coef"],
            "constructor_json_numeric_eps0.005": jk["numeric"][-1]["second_diff_coef"],
            "rel_dev_json_predicted_vs_exact": (jk["predicted_coef"] - float(c2)) / float(c2),
            "rel_dev_json_numeric_vs_json_predicted": (jk["numeric"][-1]["second_diff_coef"] - jk["predicted_coef"])
            / jk["predicted_coef"],
        }
        print(k, out[f"k={k}"])
    with open(os.path.join(HERE, "saddle_exact.json"), "w") as f:
        json.dump(out, f, indent=1)
