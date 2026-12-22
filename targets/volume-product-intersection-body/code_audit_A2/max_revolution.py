"""Largest quotient D(IK)/D(K) found among smooth convex bodies of revolution in R^3 (log rho = sum c_k P_k, k = 2..14): lower bound for the constant c_3 of Corollary 4 in this class.
Section 9.2 of constructor_A2.md reports values <= 0.55 for a sample.  Own code of the audit."""
import numpy as np
from scipy.optimize import minimize
from zonal import Zonal
Z = Zonal(3, 96); Zf = Zonal(3, 200)
ks = [2, 4, 6, 8, 10, 12, 14]


def f(x):
    c = dict(zip(ks, x)); m = Z.convex(c, 400)
    if m < 0.02: return 1 + 10 * (0.02 - m)
    with np.errstate(all='ignore'):
        a, b = Z.both(c)
    if not (np.isfinite(a) and np.isfinite(b)) or a < 1e-4 or b < 0: return 1.0
    return -b / a


best = (0, None)
for s in (0.05, -0.05, 0.09, -0.07):
    x = np.array([0.5 * s * s, s, -2.7 * s * s, 0.6 * s * s, 0, 0, 0])
    for _ in range(3):
        o = minimize(f, x, method='Nelder-Mead', options=dict(maxfev=900, adaptive=True, initial_simplex=np.vstack([x, x + 0.01 * np.eye(7) * np.array([1, 1, .5, .3, .2, .1, .1])[:, None]])))
        x = o.x
    c = dict(zip(ks, x)); a, b = Zf.both(c)
    print(f"start {s:+.2f}: quotient {b/a:.4f} at D(K) = {a:.4f}, convexity margin {Zf.convex(c):.3f}, c = {np.round(x,4).tolist()}", flush=True)
