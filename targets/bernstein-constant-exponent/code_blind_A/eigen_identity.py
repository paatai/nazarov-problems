"""Evidence only (floating point, double precision).

(1) lambda(p): largest eigenvalue of (2/Gamma(p)) (xy)^{p/2} e^{-(x+y)/2}/(x+y).
(2) R(p) from the exact nonlinear eigenvalue identity of the report (Theorem A):
      (pi L/2) g(x) = int w(t) g(t)/(x+t) dt,  w = t^p e^{-t}/(1 - e^{-2u}),
      u(x) = x + log( |a(x+i0)| / g(x) ),  a(z) = (2/(pi L)) int w g/(t-z) dt,
    solved by fixed point iteration on a logarithmic grid (trapezoidal rule in
    s = log t; principal values by the rule that uses every second node).
Usage: python3 eigen_identity.py p1 p2 ...
"""
import sys
import numpy as np
from scipy.special import gammaln


def setup(p, n=1600):
    # t = e^s; the weight t^p e^{-t}/Gamma(p) lives around t ~ p
    smin = -36.0 / min(p, 1.5) - 2.0
    smax = np.log(p + 60 + 14 * np.sqrt(p))
    s = np.linspace(smin, smax, n)
    return s, s[1] - s[0], np.exp(s)


def top(A, v0=None):
    v = np.ones(A.shape[0]) if v0 is None else v0
    v = v / np.linalg.norm(v)
    lam = 0.0
    for _ in range(4000):
        y = A @ v
        l2 = np.linalg.norm(y)
        y /= l2
        if np.max(np.abs(y - v)) < 1e-15:
            v = y
            lam = l2
            break
        v, lam = y, l2
    return v @ (A @ v), v


def lam(p, n=1600):
    s, h, t = setup(p, n)
    w0 = np.exp(p * s - t - gammaln(p))
    q = np.sqrt(w0 * t * h)
    A = 2 * np.outer(q, q) / (t[:, None] + t[None, :])
    return top(A)[0]


def R_fixed_point(p, n=1600, iters=400, tol=1e-13):
    s, h, t = setup(p, n)
    w0 = np.exp(p * s - t - gammaln(p))
    u = t.copy() * 1.5
    K = 1.0 / (t[:, None] + t[None, :])
    idx = np.arange(n)
    odd = ((idx[:, None] - idx[None, :]) % 2) == 1
    D = np.where(odd, 1.0 / np.where(odd, t[None, :] - t[:, None], 1.0), 0.0)
    v = None
    Rold = 0
    for it in range(iters):
        w = w0 / (-np.expm1(-2 * u))
        q = np.sqrt(w * t * h)
        R, v = top(2 * np.outer(q, q) * K, v)
        g = 2 / R * (K @ (q * v))           # eigenfunction g (up to scale)
        f = w * g                           # density
        pv = 2 * h * (D @ (f * t))
        absa = 2 / R * np.hypot(pv, np.pi * f)
        unew = t + np.log(absa / g)
        unew = np.maximum(unew, t)
        near = (t > p / 20) & (t < 3 * p + 20)
        du = np.max(np.abs(unew - u)[near])
        u = 0.5 * u + 0.5 * unew
        if abs(R - Rold) < tol and du < 1e-10:
            break
        Rold = R
    sinv = np.pi * f / np.hypot(pv, np.pi * f)
    R_fixed_point.v = np.arctan2(np.pi * f, pv)
    return R, it, t, u, sinv, g


def ratio_exact(p, t, u, g, n=1600):
    """3^p (R - lambda)/lambda from the exact formula N/D of the report."""
    s, h, t = setup(p, n)
    w0 = np.exp(p * s - t - gammaln(p))
    q = np.sqrt(w0 * t * h)
    K = 1.0 / (t[:, None] + t[None, :])
    l, v = top(2 * np.outer(q, q) * K)
    g0 = 2 / l * (K @ (q * v))
    e = np.exp(p * np.log(3.0) + p * s - t - gammaln(p) - 2 * u) / (-np.expm1(-2 * u))
    N = np.sum(e * g * g0 * t) * h
    D = np.sum(w0 * g * g0 * t) * h
    return l, N / D


if __name__ == "__main__":
    for a in sys.argv[1:]:
        p = float(a)
        R, it, t, u, sinv, g = R_fixed_point(p)
        l, rat = ratio_exact(p, t, u, g)
        lgam = gammaln(p)
        logmu = np.log(R) + lgam + np.log(max(abs(np.sin(np.pi * p / 2)), 1e-300)) - np.log(np.pi)
        mask = (t > 0.02) & (t < min(4 * p + 10, 200))
        with np.errstate(all='ignore'):
         res = np.max(np.abs(np.exp(np.log(sinv) + np.log(np.sinh(np.minimum(u, 600))) + np.log(R / np.pi) + lgam - p * np.log(t)) - 1)[mask])
        print("p=%-6g lambda=%.12f R=%.12f mu=%.12g 3^p(R-lam)=%.6f its=%d residual(EQ)=%.1e min(u-t)=%.1e"
              % (p, l, R, np.exp(logmu), l * rat, it, res, np.min(u - t)), flush=True)
