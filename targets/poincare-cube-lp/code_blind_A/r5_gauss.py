"""Gaussian analogue (CLT limit of odd symmetric cube functions):
   lambda_p = inf over odd phi of E|phi'(g)|^p / E|phi(g)|^p ,  g ~ N(0,1).
phi is piecewise linear on a grid in [0, L], constant beyond L.  Floating point only (exploration).
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm


def setup(M=300, L=5.0, sub=8, geo=None):
    if geo is None:
        x = np.linspace(0.0, L, M + 1)
    else:
        # geometric grid: first cell geo, ratio chosen so that x_M = L
        from scipy.optimize import brentq
        r = brentq(lambda q: geo * (q ** M - 1) / (q - 1) - L, 1.0 + 1e-12, 2.0)
        x = np.concatenate([[0.0], geo * np.cumsum(r ** np.arange(M))])
    dPhi = norm.cdf(x[1:]) - norm.cdf(x[:-1])
    # fine quadrature inside each cell for E|phi|^p (phi linear in the cell)
    s = (np.arange(sub) + 0.5) / sub
    xf = x[:-1, None] + (x[1:] - x[:-1])[:, None] * s[None, :]
    wf = norm.pdf(xf) * ((x[1:] - x[:-1])[:, None] / sub)
    tail = norm.sf(L)
    return x, dPhi, s, wf, tail


def ratio(v, p, data):
    x, dPhi, s, wf, tail = data
    phi = np.concatenate([[0.0], np.cumsum(v)])  # v = increments
    slope = v / (x[1:] - x[:-1])
    num = 2 * np.sum(np.abs(slope) ** p * dPhi)
    phif = phi[:-1, None] + (phi[1:] - phi[:-1])[:, None] * s[None, :]
    den = 2 * (np.sum(np.abs(phif) ** p * wf) + abs(phi[-1]) ** p * tail)
    return num / den


def solve(p, data, v0=None):
    x = data[0]
    if v0 is None:
        v0 = np.diff(np.tanh(2 * x))
    f = lambda v: np.log(ratio(np.abs(v), p, data))
    res = minimize(f, v0, method="L-BFGS-B", options={"maxiter": 20000, "maxfun": 10 ** 7})
    v = np.abs(res.x)
    return np.exp(res.fun), v


if __name__ == "__main__":
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    geo = float(sys.argv[2]) if len(sys.argv) > 2 else None
    geo = None if geo == 0 else geo
    ps = [float(a) for a in sys.argv[3:]] or [1.05, 1.1, 1.11, 1.1122, 1.115, 1.12, 1.13]
    data = setup(M=M, geo=geo)
    v = None
    for p in ps:
        r, v = solve(p, data, v)
        phi = np.concatenate([[0.0], np.cumsum(v)])
        phi /= phi[-1]
        x = data[0]
        i50 = np.searchsorted(phi, 0.5)
        i99 = np.searchsorted(phi, 0.99)
        print(f"M={M} p={p:.5f} lambda_p ~ {r:.6f}  phi=0.5 at x={x[i50]:.3f}, phi=.99 at x={x[i99]:.3f}", flush=True)
