"""Saddle coefficients of Section 6.9 by a different route than code/saddle_check.py and code/saddle_exact.py.

mu_eps = (1 + eps P_k(v_3)) H^2.  The support function h_eps = 2 pi + eps H_k is computed by the circle-kernel
quadrature of projection_areas.py (no multipliers lambda_k are used); the volume by the disc method
   V = int_0^pi pi r(th)^2 (h + h'') sin(th) dth,   r = h sin th + h' cos th   (meridian of a body of revolution),
which is a cubic form in h, so V(eps) is exactly cubic; Q(eps) = int h_eps d mu_eps is quadratic.
The eps^2 coefficient of log V - (3/2) log Q is extracted exactly from values at several eps and compared with
-3/20, 1/576, -3/1024 (k = 2, 4, 6).
"""
import json
import os
import sys
from fractions import Fraction

import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss, legval

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from projection_areas import H_of_c, quad_tools  # noqa


def Pk(k, x):
    return legval(x, np.eye(k + 1)[k])


def main():
    out = {}
    expected = {2: Fraction(-3, 20), 4: Fraction(1, 576), 6: Fraction(-3, 1024)}
    nodes = 129
    cc = np.cos(np.arange(nodes) * np.pi / (nodes - 1))
    th_g, th_w = leggauss(400)
    th = (th_g + 1) * np.pi / 2
    thw = th_w * np.pi / 2
    cg, cw = leggauss(200)
    for k in (2, 4, 6):
        f, F_int = quad_tools(lambda t, k=k: Pk(k, np.sqrt(t)))
        Hk = H_of_c(f, F_int, np.abs(cc))
        co = C.chebfit(cc, Hk, nodes - 1)
        lam_fit = float(np.max(np.abs(Hk)) / np.max(np.abs(Pk(k, cc))))
        lam_k = float(Hk[0] / Pk(k, 1.0))
        resid_funk_hecke = float(np.max(np.abs(Hk - lam_k * Pk(k, cc))))
        d1, d2 = C.chebder(co), C.chebder(co, 2)

        def V_of(eps):
            c = np.cos(th)
            s = np.sin(th)
            h = 2 * np.pi + eps * C.chebval(c, co)
            H1 = eps * C.chebval(c, d1)
            H2 = eps * C.chebval(c, d2)
            hp = -s * H1
            hpp = s ** 2 * H2 - c * H1
            r = h * s + hp * c
            return float(np.sum(thw * np.pi * r ** 2 * (h + hpp) * s))

        def Q_of(eps):
            h = 2 * np.pi + eps * C.chebval(cg, co)
            return float(2 * np.pi * np.sum(cw * h * (1 + eps * Pk(k, cg))))

        es = np.array([-0.3, -0.15, 0.0, 0.15, 0.3])
        Vs = np.array([V_of(e) for e in es])
        Qs = np.array([Q_of(e) for e in es])
        Vc = np.polyfit(es, Vs, 3)[::-1]          # V0, V1, V2, V3
        Qc = np.polyfit(es, Qs, 2)[::-1]
        V0, V1, V2 = Vc[0], Vc[1], Vc[2]
        Q0, Q1, Q2 = Qc[0], Qc[1], Qc[2]
        c2 = V2 / V0 - V1 ** 2 / (2 * V0 ** 2) - 1.5 * (Q2 / Q0 - Q1 ** 2 / (2 * Q0 ** 2))
        # small-eps second differences as a further check
        e = 1e-3
        logF = lambda x: np.log(V_of(x)) - 1.5 * np.log(Q_of(x))
        sd = (logF(e) + logF(-e) - 2 * logF(0.0)) / (2 * e * e)
        out[f"k={k}"] = {"lambda_k from quadrature": lam_k, "lambda_k/pi": lam_k / np.pi,
                         "Funk-Hecke residual max|H_k - lambda_k P_k|": resid_funk_hecke,
                         "V0": V0, "V0/(32 pi^4/3)": V0 / (32 * np.pi ** 4 / 3), "V1": V1, "Q0": Q0, "Q1": Q1,
                         "coef_eps2": c2, "expected": str(expected[k]), "expected_float": float(expected[k]),
                         "rel_err": (c2 - float(expected[k])) / float(expected[k]),
                         "second_difference_eps1e-3": sd}
        print(k, out[f"k={k}"], flush=True)
    with open(os.path.join(HERE, "saddle_disc_method.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
