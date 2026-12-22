# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  The constant 3/16 of Theorem 3 for very large p.  First-order form of (5.3): h, u are replaced by h_0, u_0 of the eigenfunction
(relative error O(3^-p)); near x = p/3 the density tau_0 is < e^{-0.43 p} of its maximum, so e^{-(u_0-x)} = int tau_0/(t+x) / int tau_0/(t-x) there.
Own quadrature (Gauss-Legendre on the two windows).  Used for p >= 80 only: the mass of tau_0 below p/2, which is dropped in H_0, is of order e^{-0.19 p}."""
import numpy as np
from math import lgamma, log, sqrt

g, wg = np.polynomial.legendre.leggauss(400)

def val(p):
    a, b = max(p - 13 * sqrt(p), p * 0.02), p + 16 * sqrt(p) + 20
    t = (a + b) / 2 + (b - a) / 2 * g; wt = (b - a) / 2 * wg
    lw = p * np.log(t) - t - lgamma(p + 1)                       # w_p/Gamma(p+1)
    W = np.exp(lw)
    C = 1 / (t[:, None] + t[None, :])
    tau = W / (t + p); tau /= np.sum(wt * tau)
    for _ in range(400):
        h = C @ (wt * tau); new = W * h; mu = np.sum(wt * new); new /= mu
        if np.max(np.abs(new - tau)) < 1e-16 * np.max(tau): break
        tau = new
    lam = 2 * p * mu                                              # lambda = 2 lambda_1/Gamma(p)
    den = np.sum(wt * W * h * h)
    y = t                                                         # y = 3x runs over the same window
    x = y / 3; wx = wt                                            # int x^p e^{-3x} dx = 3^{-p-1} int y^p e^{-y} dy
    hx = (1 / (x[:, None] + t[None, :])) @ (wt * tau)
    Hx = (1 / (t[None, :] - x[:, None])) @ (wt * tau) if np.max(x) < a else np.array([np.sum(wt[t > xx * 1.5] * tau[t > xx * 1.5] / (t[t > xx * 1.5] - xx)) for xx in x])
    e2 = np.exp(-2 * x) * (hx / Hx) ** 2                          # e^{-2 u_0}
    num = np.sum(wx * W * hx ** 2 * (hx / Hx) ** 2 / (1 - e2)) / 3
    return lam, lam * num / den                                   # lambda and 3^p lambda Q_0

if __name__ == "__main__":
    P = [80, 120, 160, 240, 320, 480, 640, 960, 1280]
    V = {}
    for p in P:
        l, q = val(float(p)); V[p] = q
        print(f"p={p}: lambda={l:.13f}  3^p lambda Q_0 = {q:.12f}   p(3/16 - .) = {p * (3 / 16 - q):.6f}")
    for tr in ([80, 160, 320], [160, 320, 640], [320, 640, 1280], [80, 160, 320, 640], [160, 320, 640, 1280]):
        A = np.vander(1 / np.array(tr, float), len(tr), increasing=True)
        print("extrapolation in powers of 1/p,", tr, ":", np.linalg.solve(A, np.array([V[p] for p in tr]))[:3], "  3/16 =", 3 / 16)
