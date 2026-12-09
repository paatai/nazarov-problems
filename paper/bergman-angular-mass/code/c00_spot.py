"""Hostile audit A, item 7 (A5 numerics): independent re-evaluation of ||f||_1/||Re f||_1 lower bounds for C00."""
import numpy as np
from scipy.optimize import minimize

def grid(NR, NT):
    x, w = np.polynomial.legendre.leggauss(NR)
    r = 0.5 * (x + 1)
    th = (np.arange(NT) + 0.37) * 2 * np.pi / NT
    Z = r[:, None] * np.exp(1j * th[None, :])
    W = (0.5 * w * r)[:, None] * (2 * np.pi / NT) * np.ones((1, NT))
    return [Z ** k for k in range(1, 5)], W


def ratio(c, G):
    POW, W = G
    f = sum(ck * POW[k] for k, ck in enumerate(c))
    return np.sum(W * np.abs(f)) / np.sum(W * np.abs(f.real))


FINE, COARSE = grid(1000, 4000), grid(160, 640)
print(f"i z            : {ratio([1j], FINE):.6f}  (pi/2 = {np.pi / 2:.6f})", flush=True)
print(f"i(z - z^3/3)   : {ratio([1j, 0, -1j / 3], FINE):.6f}  (claimed 1.70312)", flush=True)
for n in (3, 4):
    best, bestp = 0, None
    rng = np.random.default_rng(1)
    for trial in range(4):
        p0 = 0.5 * rng.normal(size=2 * (n - 1))
        fun = lambda p: -ratio([1j] + list(p[: n - 1] + 1j * p[n - 1:]), COARSE)
        res = minimize(fun, p0, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-6, fatol=1e-8))
        if -res.fun > best:
            best, bestp = -res.fun, res.x
    c = [1j] + list(bestp[: n - 1] + 1j * bestp[n - 1:])
    print(f"max over deg <= {n}, f(0)=0: coarse {best:.6f}, same polynomial on fine grid {ratio(c, FINE):.6f}"
          f"  (claimed {dict([(3, 1.7807), (4, 1.7902)])[n]})", flush=True)
    print("   coefficients of z^1..z^%d:" % n, np.array2string(np.array(c), precision=6), flush=True)
