"""Threshold M_1(f) for separable data theta_0 = lam*(f(x1) - f(x2)) on T^2 (2pi-periodic).

At x0 = (xi, xi), xi = argmax |f'|, the first time derivative of |grad theta|^2/2 at t = 0 equals
  lam^3 * 2 f'(xi)^2 * (-|D| f)(xi)  -  lam^2 * 2 f'(xi) * (|D| f')(xi),
so growth at t = 0+ holds iff ||theta_0||_inf = lam*osc(f) > M_1(f) := osc(f) * (|D|f')(xi) / (f'(xi) * (-(|D| f)(xi))).
f is a real trigonometric polynomial f(x) = sum_k a_k cos(kx) + b_k sin(kx), k = 1..K.
"""
import numpy as np
from scipy.optimize import minimize

NGRID = 1 << 14
X = np.linspace(0, 2 * np.pi, NGRID, endpoint=False)


def evals(a, b, x):
    k = np.arange(1, len(a) + 1)[:, None]
    c, s = np.cos(k * x), np.sin(k * x)
    a, b = a[:, None], b[:, None]
    f = (a * c + b * s).sum(0)
    fp = (-a * k * s + b * k * c).sum(0)
    Df = (k * (a * c + b * s)).sum(0)            # |D| f
    Dfp = (k * (-a * k * s + b * k * c)).sum(0)  # |D| f'
    fpp = (-a * k * k * c - b * k * k * s).sum(0)
    return f, fp, Df, Dfp, fpp


def M1(params, K, refine=True):
    a, b = params[:K], params[K:]
    f, fp, Df, Dfp, _ = evals(a, b, X)
    i = np.argmax(np.abs(fp))
    xi = X[i]
    if refine:  # Newton on f'' = 0 near the grid maximum
        for _ in range(30):
            _, fp1, _, _, fpp1 = evals(a, b, np.array([xi]))
            k = np.arange(1, K + 1)
            fppp = (a * k**3 * np.sin(k * xi) - b * k**3 * np.cos(k * xi)).sum()
            if abs(fppp) < 1e-14:
                break
            xi = xi - fpp1[0] / fppp
    f1, fp1, Df1, Dfp1, _ = [v[0] for v in evals(a, b, np.array([xi]))]
    osc = f.max() - f.min()
    if Df1 >= 0:
        return np.inf, xi
    return osc * Dfp1 / (fp1 * (-Df1)), xi


def family_c(c):
    return M1(np.array([0.0, c, 1.0, 0.0]), 2)


if __name__ == "__main__":
    print("family f = sin x + c cos 2x:")
    best = (np.inf, None)
    for c in np.linspace(0.02, 1.5, 149):
        m, xi = family_c(c)
        if m < best[0]:
            best = (m, c)
    print("  best c = %.3f  M1 = %.4f" % (best[1], best[0]))
    for c in [0.1, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5]:
        m, xi = family_c(c)
        print("  c=%.3f  M1=%.5f  xi=%.6f" % (c, m, xi))
    rng = np.random.default_rng(0)
    for K in [2, 3, 4, 6]:
        bestK = (np.inf, None)
        for trial in range(60):
            p0 = rng.normal(size=2 * K)
            obj = lambda p: min(M1(p, K)[0], 1e6)
            r = minimize(obj, p0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-7, fatol=1e-9))
            if r.fun < bestK[0]:
                bestK = (r.fun, r.x)
        p = bestK[1] / np.max(np.abs(bestK[1]))
        print("K=%d  best M1 = %.4f  params(a;b) = %s" % (K, bestK[0], np.array2string(p, precision=4)))
