"""Independent numerical check of I(t) = int B_p(D f_t) dA for the function f of the report.

u = d_z f = 1_{B(0,1)} + sum_{+-} (4*1_{B(+-1/2,1/8)} - 1_{B(+-1/2,1/4)}),  f_t = sum of radial stretches about 0, +-1/2:
for a radial density v with means m(r) = (2/r^2) int_0^r v rho drho:  d_z = v,  d_zbar = -e^{2 i theta}(m - v).
Heat extension of 1_{B(0,R)}:  P(|r e1 + sqrt(2t) Z| <= R) = ncx2.cdf(R^2/2t, 2, r^2/2t).
Quadrature: polar Gauss-Legendre x trapezoid; exact tail outside R_max, where D f_t = D(1/zbar) up to exp. small terms.
Also printed: the prediction of the second variation for large t (quadrupole term), see the report.
"""
import numpy as np
from scipy.stats import ncx2
from scipy.interpolate import CubicSpline

def profiles(R, t, rmax):
    n = 6000
    r = np.linspace(0, rmax, n + 1); h = r[1] - r[0]
    ev = lambda q: ncx2.cdf(R * R / (2 * t), 2, q * q / (2 * t))
    v = ev(r); vm = ev(r[:-1] + h / 2)
    # Simpson for int_0^r v rho drho
    c = np.concatenate([[0], np.cumsum(h / 6 * (v[:-1] * r[:-1] + 4 * vm * (r[:-1] + h / 2) + v[1:] * r[1:]))])
    m = np.empty_like(r); m[0] = v[0]; m[1:] = 2 * c[1:] / r[1:] ** 2
    return CubicSpline(r, v), CubicSpline(r, m)

def Bp(x, y, p):
    return ((p - 1) * y - x) * (x + y) ** (p - 1) if p >= 2 else (x / (p - 1) - y) * (x + y) ** (p - 1)

def I(t, ps, bubbles=True, nr=60, nth=256, panels=28):
    rmax = 1 + 11 * np.sqrt(t) + .2
    pr = {R: profiles(R, t, rmax + .6) for R in (1., .25, .125)}
    edges = np.unique(np.concatenate([np.linspace(0, min(1.3, rmax), 14), np.geomspace(min(1.3, rmax), rmax, panels - 13)[1:] if rmax > 1.3 else []]))
    x, w = np.polynomial.legendre.leggauss(nr)
    th = 2 * np.pi * (np.arange(nth) + .5) / nth
    res = np.zeros(len(ps))
    comp = [(0., 1., 1.)] + ([(s * .5, c, R) for s in (1, -1) for c, R in ((4., .125), (-1., .25))] if bubbles else [])
    for a, b in zip(edges[:-1], edges[1:]):
        r = (a + b) / 2 + (b - a) / 2 * x; wr = (b - a) / 2 * w * r * 2 * np.pi / nth
        z = r[:, None] * np.exp(1j * th)[None]
        ap = 0; am = 0
        for cen, c, R in comp:
            zz = z - cen; q = np.abs(zz); v = pr[R][0](q); m = pr[R][1](q)
            ap = ap + c * v; am = am - c * (zz / q) ** 2 * (m - v)
        X, Y = np.abs(ap), np.abs(am)
        for i, p in enumerate(ps):
            res[i] += np.sum(wr[:, None] * Bp(X, Y, p))
    tail = np.array([np.pi * rmax ** (2 - 2 * p) * (1 if p >= 2 else -1 / (p - 1)) for p in ps])
    return res + tail

def predict(t, p):
    """second variation: f_t ~ radial + quadrupole, potential perturbation d^4 (mu31/96) rho^2 Gamma cos 2theta, d=t^{-1/2}."""
    q = np.pi / 2 * (4 / 8 ** 4 - 1 / 4 ** 4); mu31 = 1.5 * q
    s = np.linspace(1e-6, 30, 400001); G = np.exp(-s ** 2 / 4) / (4 * np.pi)
    m = -np.expm1(-s ** 2 / 4) / s ** 2; v = m - np.pi * G
    K = p * (p - 1) * (p - 2) / 2 if p > 2 else p * (2 - p) / 2
    J = np.trapezoid(m ** (p - 3) * 2 * v / s ** 3 * (mu31 / 96 * s ** 2 * G) ** 2, s)
    return t ** (1 - p - 4) * 6 * np.pi * K * J

if __name__ == "__main__":
    ps = [1.2, 1.5, 3., 4., 6.]
    print("p =", ps)
    print("radial control (f0 without the two bubbles), I(t):", {t: np.round(I(t, ps, bubbles=False), 11).tolist() for t in (.01, .1)})
    for t in [1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, .06, .1, .2]:
        v = I(t, ps)
        print(f"t={t:<7} I(t) =", " ".join(f"{a:12.5e}" for a in v), "   ratio to large-t prediction:", " ".join(f"{a/predict(t,p):7.3f}" for a, p in zip(v, ps)), flush=True)
