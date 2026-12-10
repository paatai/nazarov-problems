"""Second variation of F(mu) = |Z(mu)| / <C mu, mu>^{3/2} at the ball along zonal harmonics (constructor_B.md, Section 8).

mu = (1 + eps P_k(v_3)) sigma.  h = C g = 2 pi + eps lambda_k P_k(u_3); curvature function f = 4 pi^2 U W (Lemma 2.1,
Prop. 3.1, valid for any continuous psi); V = (1/3) int h f dsigma; Q = int h g dsigma.
Prediction: log F(eps) - log F(0) = coef * eps^2 + O(eps^3),
  coef = (3 lambda_k / (16 pi^3)) [lambda_k (1 - k(k+1)/2) - pi] * 4 pi / (2k+1).
"""
import json, os
import numpy as np
from numpy.polynomial import legendre as L
from scipy.special import roots_jacobi

xw, ww = roots_jacobi(200, 0.5, -0.5); xu, wu = roots_jacobi(200, -0.5, 0.5)
XW, WW = 0.5 * (1 + xw), ww * 0.5 * (2 / np.pi)
XU, WU = 0.5 * (1 + xu), wu * 0.5 * (2 / np.pi)
zg, wg = L.leggauss(400)


def lam(k):  # cosine transform multiplier, 2 pi int_{-1}^1 |t| P_k(t) dt
    t, w = L.leggauss(400)
    return 2 * np.pi * np.sum(w * np.abs(t) * L.legval(t, np.eye(k + 1)[k]))


def logF(k, eps):
    Pk = np.eye(k + 1)[k]
    psi = lambda t: 1 + eps * L.legval(np.sqrt(t), Pk)
    s = 1 - zg ** 2
    W = np.array([WW @ psi(si * XW) for si in s]); U = np.array([WU @ psi(si * XU) for si in s])
    f = 4 * np.pi ** 2 * U * W
    h = 2 * np.pi + eps * lam(k) * L.legval(zg, Pk)
    g = 1 + eps * L.legval(zg, Pk)
    V = (1 / 3) * 2 * np.pi * np.sum(wg * h * f)
    Q = 2 * np.pi * np.sum(wg * h * g)
    return np.log(V) - 1.5 * np.log(Q), V, Q


out = {}
for k in (2, 4, 6):
    lk = lam(k)
    pred = (3 * lk / (16 * np.pi ** 3)) * (lk * (1 - k * (k + 1) / 2) - np.pi) * 4 * np.pi / (2 * k + 1)
    l0, V0, Q0 = logF(k, 0.0)
    rows = []
    for eps in (0.02, 0.01, 0.005):
        lp = logF(k, eps)[0]; lm = logF(k, -eps)[0]
        rows.append({"eps": eps, "second_diff_coef": float((lp + lm - 2 * l0) / (2 * eps ** 2))})
    out[f"k={k}"] = {"lambda_k": float(lk), "predicted_coef": float(pred), "numeric": rows,
                     "V0": float(V0), "V0_exact": float(4 * np.pi / 3 * (2 * np.pi) ** 3), "Q0": float(Q0), "Q0_exact": float(8 * np.pi ** 2)}
    print(k, lk, pred, rows)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "saddle_check.json"), "w"), indent=1)
