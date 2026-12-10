"""Residuals of (E) and (E') for the stored solutions S1-S4, with adaptive quadrature (paper audit 1, version 2).

    (E)  psi(1-s) = U(s) W(s),        (E')  s W(s)^2 = int_{1-s}^1 psi,

with W, U computed by adaptive quadrature with algebraic endpoint weights (modified Clenshaw-Curtis moments), not by
the trapezoidal rule of the record. The stored solutions (values at Chebyshev-Lobatto points) are interpolated by
Chebyshev series. Also psi(1) - psi(0)^2 and the signs of U, W on a grid. Output: indep_stored_residuals.json.

Run: nice -n 10 python3 -B indep_stored_residuals.py
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")
FILES = {"S1": "r8_search_N32_seed0_sol2_N256.npy", "S2": "r8_search_N32_seed0_sol3_N256.npy",
         "S3": "r8_search_N32_seed0_sol1_N256.npy", "S4": "r8_search_osc_N96_seed22_sol1_N320.npy"}


def load(fn):
    p = np.load(os.path.join(CODE, fn))
    N = p.size - 1
    t = (1 - np.cos(np.arange(N + 1) * np.pi / N)) / 2
    t = (t + (1 - t[::-1])) / 2
    return C.chebfit(2 * t - 1, p, N)


def WU(c, s):
    k = np.arange(c.size)
    f = lambda x: c @ np.cos(k * np.arccos(min(1.0, max(-1.0, 2 * s * x - 1))))  # noqa: E731
    kw = dict(limit=500, epsabs=1e-15, epsrel=2e-14)
    w = quad(f, 0, 1, weight="alg", wvar=(-0.5, 0.5), **kw)[0]
    u = quad(f, 0, 1, weight="alg", wvar=(0.5, -0.5), **kw)[0]
    return 2 / np.pi * w, 2 / np.pi * u


def main():
    rng = np.random.default_rng(7)
    s_pts = np.concatenate([[0.0, 1e-3, 0.5, 1 - 1e-3, 1.0], rng.random(55)])
    out = {}
    for name, fn in FILES.items():
        c = load(fn)
        ci = C.chebint(c, lbnd=-1)  # antiderivative in x = 2t - 1
        psi = lambda t: C.chebval(2 * np.asarray(t) - 1, c)  # noqa: E731
        Psi = lambda t: C.chebval(2 * np.asarray(t) - 1, ci) / 2  # int_0^t psi  # noqa: E731
        m = float(np.max(np.abs(psi(np.linspace(0, 1, 100001)))))
        rE, rEp = [], []
        for s in s_pts:
            w, u = WU(c, s)
            rE.append(abs(psi(1 - s) - u * w))
            rEp.append(abs(s * w * w - (Psi(1.0) - Psi(1 - s))))
        ss = np.linspace(0, 1, 201)
        g = np.array([WU(c, s) for s in ss])
        out[name] = dict(file=fn, max_abs_psi=m, maxres_E=float(max(rE)), maxres_E_rel=float(max(rE) / m ** 2),
                         maxres_Eprime=float(max(rEp)), maxres_Eprime_rel=float(max(rEp) / m ** 2),
                         psi1_minus_psi0sq_rel=float((psi(1.0) - psi(0.0) ** 2) / psi(0.0) ** 2),
                         integral=float(Psi(1.0)), W_min=float(g[:, 0].min()), W_max=float(g[:, 0].max()),
                         U_sign_changes=int(np.sum(np.sign(g[1:, 1]) != np.sign(g[:-1, 1]))),
                         W_sign_changes=int(np.sum(np.sign(g[1:, 0]) != np.sign(g[:-1, 0]))))
        print(name, json.dumps(out[name]), flush=True)
    with open(os.path.join(HERE, "indep_stored_residuals.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
