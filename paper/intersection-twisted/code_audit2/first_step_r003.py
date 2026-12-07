"""Paper audit 2: adjudicate the r = 0.03 first-step discrepancy between quad and the grid transform of orbit_dbm.py.

rho_IK(alpha) is computed three ways at selected alpha: (a) quad with breakpoints, (b) closed form at alpha = pi/2,
(c) composite Gauss-Legendre on subintervals split at the kinks (independent of quad's adaptivity).
"""
import os
import sys

os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code"))
import orbit_dbm as ob  # noqa: E402

r, ell = 0.03, 0.925 / (1.5 * 0.0009)
xg, wgl = np.polynomial.legendre.leggauss(40)


def rho_c(c):
    c = np.asarray(c, dtype=float)
    s = np.sqrt(np.clip(1 - c * c, 0, None))
    with np.errstate(divide="ignore"):
        cyl = np.minimum(np.where(c > 0, ell / c, np.inf), np.where(s > 0, r / s, np.inf))
    return np.maximum(1.0, cyl)


def gl(f, a, b, pieces):
    edges = np.linspace(a, b, pieces + 1)
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        x = 0.5 * (hi - lo) * xg + 0.5 * (hi + lo)
        tot += 0.5 * (hi - lo) * (wgl * f(x)).sum()
    return tot


def rho_I_gl(alpha):
    sa = np.sin(alpha)
    c1 = np.sqrt(1 - r * r)
    c2 = ell / np.sqrt(ell * ell + r * r)
    pts = [0.0]
    for c in (c2, c1):
        if sa > c:
            pts.append(np.arccos(c / sa))
    pts = sorted(pts) + [np.pi / 2]
    f = lambda s: rho_c(sa * np.cos(s)) ** 2
    tot = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        # geometric refinement towards the left end, where the integrand of the tip piece varies on the scale of hi - lo
        tot += gl(f, lo, hi, 64)
    return 2 * tot


rgrid = np.maximum(1.0, np.minimum(ell / np.maximum(ob.COSG, 1e-300), r / np.maximum(ob.SING, 1e-300)))
rIg = ob.I(rgrid)
exact_axis = np.pi + 4 * r * ell - 2 * (r * np.sqrt(1 - r * r) + np.arcsin(r))
print(f"alpha = pi/2: closed form {exact_axis:.8f}, GL {rho_I_gl(np.pi / 2):.8f}, grid {rIg[-1]:.8f}")
for i in [0, 1500, 3000, 4500, 5000, 5500, 5800, 5900, 5950, 5980, 5990, 5995, 5999]:
    a = ob.G[i]
    v = rho_I_gl(a)
    print(f"i={i:5d}  pi/2-alpha={np.pi / 2 - a:.3e}  GL {v:.8f}  grid {rIg[i]:.8f}  rel {abs(rIg[i] - v) / v:.1e}")
