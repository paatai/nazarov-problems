# Curated by Paata Ivanisvili
# p = 4, one Gaussian variable: minimize R(f) = E f^3 Lf / (d E f^4) over Hermite degrees [d, D].
# Rescaled L-BFGS (variables y_a = c_a 3^{(a-d)/2}), random + exponential starts, continuation in D.
# usage: python3 gauss1d.py d1 d2 ... ; for each d the space [d, D] grows: D = 2d+8, 3d+16
import sys
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.optimize import minimize

rng = np.random.default_rng(0)


def setup(d, D):
    Q = 2 * D + 2
    x, w = roots_hermitenorm(Q)
    w = w / w.sum()
    V = np.zeros((Q, D + 1))
    V[:, 0] = np.exp(np.log(np.maximum(w, 1e-320)) / 4)
    V[:, 1] = x * V[:, 0]
    for a in range(1, D):
        V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
    deg = np.arange(d, D + 1).astype(float)
    s = 3.0 ** (-(deg - d) / 2)
    return x, V[:, d:] * s[None, :], deg, s


def make(V, deg, d):
    def fun(y):
        f = V @ y
        g = V @ (deg * y)
        f3 = f ** 3
        A, B = (f3 * g).sum(), (f3 * f).sum()
        dA = 3 * V.T @ (f * f * g) + deg * (V.T @ f3)
        dB = 4 * V.T @ f3
        r = A / (d * B)
        return r, (dA / A - dB / B) * r
    return fun


def solve(d, D, starts):
    x, V, deg, s = setup(d, D)
    fun = make(V, deg, d)
    best = None
    for y0 in starts(deg, s):
        y0 = y0 / np.abs(V @ y0).max()
        res = minimize(fun, y0, jac=True, method="L-BFGS-B",
                       options={"maxiter": 5000, "maxfun": 8000, "maxcor": 30, "ftol": 1e-15, "gtol": 1e-11})
        if best is None or res.fun < best[0]:
            best = (res.fun, res.x)
    y = best[1]
    f = V @ y
    bulk = f ** 4 / (f ** 4).sum()
    c = y * s
    return best[0], y, s, deg, bulk @ x, (c * c * deg).sum() / (c @ c) / d


def exp_and_random(d, prev=None):
    def starts(deg, s):
        la = np.array([0.0] + list(np.cumsum(np.log(np.arange(1, int(deg[-1]) + 1))) / 2))[int(deg[0]):]
        for tau in np.sqrt(d) * np.array([0.4, 0.6, 0.8, 1.0, 1.3]):
            e = deg * np.log(tau) - la
            c = np.exp(e - e.max())
            yield c / s
            yield c / s * (-1.0) ** deg
        for r in range(6):
            c = rng.standard_normal(len(deg)) * np.exp(-rng.uniform(0.1, 0.8) * (deg - d))
            yield c / s
        if prev is not None:
            c = np.zeros(len(deg))
            n = min(len(prev), len(deg))
            c[:n] = prev[:n]
            for eps in (0.0, 1e-3, 1e-2):
                yield (c + eps * np.abs(c).max() * rng.standard_normal(len(c)) * np.exp(-0.3 * (deg - d))) / s
    return starts


if __name__ == "__main__":
  for d in [int(t) for t in sys.argv[1:]]:
      prev = None
      for D in (2 * d + 8, 3 * d + 16):
          r, y, s, deg, xb, md = solve(d, D, exp_and_random(d, prev))
          prev = y * s
          print("d=%3d D=%3d  inf R = %.6f   L4-bulk mean x/sqrt(d) = %+.3f  L2 mean degree/d = %.3f"
                % (d, D, r, xb / np.sqrt(d), md), flush=True)
