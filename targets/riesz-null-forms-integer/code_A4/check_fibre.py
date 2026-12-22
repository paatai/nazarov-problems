# Curated by Paata Ivanisvili
"""Numerical test of Theorem 8(a), formula (8.1) (evidence only): B = V L of order s, j = 2s-d, B' = I_j B computed by the triple integral (3.2) of [A] on a grid of the
cylinder, multipliers of B' and of B by quadrature in dimension d; their quotient is compared with pi^j |Gamma((d-s+l)/2+i eta)/Gamma((s+l)/2+i eta)|^2.
Coarse grids: the expected accuracy is about 1 percent.     usage: python3 check_fibre.py            (numpy, scipy)
"""
import json
import math
import os
from fractions import Fraction as Fr

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, loggamma, roots_jacobi

from check_duality import L_of, V

HERE = os.path.dirname(os.path.abspath(__file__))
FORMS = json.load(open(os.path.join(HERE, "..", "code_A", "forms_alldim.json")))


def panels(edges, n):
    X, W = leggauss(n)
    x = np.concatenate([a + (b - a) * (X + 1) / 2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b - a) / 2 * W for a, b in zip(edges[:-1], edges[1:])])
    return x, w


def ev(B, P, Q, R):
    return sum(v * P ** a * Q ** b * R ** c for a, b, c, v in B)


def fibre(B, j, P, Q, R, nr=(0, 0.1, 0.25, 0.5, 1, 2, 4, 9, 30, 200), m=7, nx=24):
    """I_j B at arrays P,Q,R (one-dimensional), formula (3.2)"""
    r, wr = panels(np.array(nr, float), m)
    xi, wx = roots_jacobi(nx, (j - 3) / 2, (j - 3) / 2)
    r1, r2, x = np.meshgrid(r, r, xi, indexing="ij")
    w = (np.multiply.outer(np.multiply.outer(wr, wr), wx) * (r1 * r2) ** (j - 1)).ravel()
    r1, r2, x = r1.ravel(), r2.ravel(), x.ravel()
    g = r1 ** 2 + r2 ** 2 - 2 * r1 * r2 * x
    out = np.array([np.dot(w, ev(B, p + r1 ** 2, q + r2 ** 2, c + g)) for p, q, c in zip(P, Q, R)])
    return 2 ** j * math.pi ** (j - 1) / math.gamma(j - 1) * out


def transform(val, d, ls, taus, t, wt, h, wh):
    la, om, out = (d - 2) / 2, 2 * np.pi ** ((d - 1) / 2) / math.gamma((d - 1) / 2), {}
    for l in ls:
        g = eval_gegenbauer(l, la, np.cos(h)) / eval_gegenbauer(l, la, 1.0) * np.sin(h) ** (d - 2)
        bl = om * (val * g) @ wh
        for tau in taus:
            out[l, tau] = 2 * np.sum(wt * bl * np.cos(tau * t))
    return out


for s, d in ((7, 10), (7, 11), (9, 13)):
    f = FORMS[str(s)]
    B = [(a, b, c, float(v)) for (a, b, c), v in V(L_of({tuple(map(int, q.split(","))): Fr(v) for q, v in f["beta"].items()}, f["H"])).items()]
    j = 2 * s - d
    t, wt = panels(np.array([0, 0.1, 0.3, 0.8, 1.6, 3, 5, 8]), 7)
    h, wh = panels(np.array([0, 0.1, 0.3, 0.7, 1.4, math.pi]), 7)
    T, TH = np.meshgrid(t, h, indexing="ij")
    P, Q, R = np.exp(T), np.exp(-T), 4 * np.sinh(T / 2) ** 2 + 4 * np.sin(TH / 2) ** 2
    ls, taus = (0, 1, 2, 3), (1.0, 3.0)
    b = transform(ev(B, P, Q, R), d, ls, taus, t, wt, h, wh)
    # scaling: I_j B(P,Q,R) with PQ=1; rescale so that the largest of P,Q is 1 (homogeneity of degree -(d-s))
    lam = np.maximum(P, Q).ravel()
    b1 = transform((fibre(B, j, P.ravel() / lam, Q.ravel() / lam, R.ravel() / lam) * lam ** (-(d - s))).reshape(P.shape), d, ls, taus, t, wt, h, wh)
    print("(s,d)=(%d,%d), j=%d, order of I_jB: %d;  quotient of the two sides of (8.1):" % (s, d, j, d - s),
          ["l=%d tau=%g: %.4f" % (l, tau, b1[l, tau] / b[l, tau] / (math.pi ** j * math.exp(2 * (loggamma((d - s + l) / 2 + 0.5j * tau) - loggamma((s + l) / 2 + 0.5j * tau)).real))) for l in ls for tau in taus], flush=True)
