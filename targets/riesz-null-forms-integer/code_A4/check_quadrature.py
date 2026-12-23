# Curated by Paata Ivanisvili
"""Numerical test of Theorem 8 (evidence only): the multipliers of V box^k L in dimension D = 2s+2k are computed by direct two-dimensional quadrature of the kernel on the
cylinder (no Gamma-function formula, no series), and compared with |((s+l)/2+i eta)_k|^2 times the multipliers of V L, computed in the same way.
usage: python3 check_quadrature.py            (numpy, scipy)
"""
import json
import math
import os
from fractions import Fraction as Fr

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer

from check_duality import L_of, beta_of, box

HERE = os.path.dirname(os.path.abspath(__file__))
FORMS = json.load(open(os.path.join(HERE, "..", "code_A", "forms_alldim.json")))


def panels(edges, n=24):
    X, W = leggauss(n)
    x = np.concatenate([a + (b - a) * (X + 1) / 2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b - a) / 2 * W for a, b in zip(edges[:-1], edges[1:])])
    return x, w


def multipliers(beta, D, ls, taus, T=14.0):
    """int e^{-i tau t} int_{S^{D-1}} (d/dt ell)(t,2 cos h) P_l(cos h) dsigma dt, integrated by parts in t; ell(t,C) = L(e^t,e^{-t},2cosh t-C)"""
    t, wt = panels(np.r_[0, np.geomspace(2e-3, 1, 9), 1.6, 2.4, 3.4, 5, 7, 10, T])
    h, wh = panels(np.r_[0, np.geomspace(2e-3, np.pi, 11)])
    t = np.r_[t, T]
    TT, HH = np.meshgrid(t, h, indexing="ij")
    R = 4 * np.sinh(TT / 2) ** 2 + 4 * np.sin(HH / 2) ** 2
    M = sum(float(b) * 2 * np.sinh((u - v) * TT) * R ** (1.0 - u - v) for (u, v), b in beta.items())
    la, om, out = (D - 2) / 2, 2 * np.pi ** ((D - 1) / 2) / math.gamma((D - 1) / 2), {}
    for l in ls:
        Ml = om * (M * eval_gegenbauer(l, la, np.cos(HH)) / eval_gegenbauer(l, la, 1.0) * np.sin(HH) ** (D - 2)) @ wh
        for tau in taus:
            out[l, tau] = 2 * (Ml[-1] * np.cos(tau * T) + tau * np.sum(wt * Ml[:-1] * np.sin(tau * t[:-1])))
    return out


for s, k in ((5, 1), (5, 2), (7, 1), (7, 3), (9, 2), (11, 1)):
    f = FORMS[str(s)]
    H = f["H"]
    beta = {tuple(map(int, q.split(","))): Fr(v) for q, v in f["beta"].items()}
    L = L_of(beta, H)
    for _ in range(k):
        L = box(L)
    D, ls, taus = 2 * s + 2 * k, (0, 1, 2, 3, 6), (0.6, 2.0, 5.0)
    b0, bk = multipliers(beta, D, ls, taus), multipliers(beta_of(L, H + k), D, ls, taus)
    worst, low = 0, 1e300
    for (l, tau), v in b0.items():
        fac = np.prod([((s + l) / 2 + i) ** 2 + tau ** 2 / 4 for i in range(k)])
        worst, low = max(worst, abs(bk[l, tau] / (fac * v) - 1)), min(low, bk[l, tau])
    print("order %2d, k=%d: pair (%d,%d); largest relative difference %.1e over l in %s, tau in %s; smallest multiplier %.3g" % (s, k, s + 2 * k, D, worst, ls, taus, low))
