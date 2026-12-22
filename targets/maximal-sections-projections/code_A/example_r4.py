"""Curated by Paata Ivanisvili
Example for the theorem in constructor_A.md: a convex body of revolution in R^4 with P_K constant (value of the unit ball) and M_K = c_1 < c_2 on a range of directions.
The body is built as in the proof (invariant curve of S = iota_2 iota_1, two scalar conditions); then M_K is computed directly from its definition."""
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import fsolve, minimize_scalar
from scipy.integrate import quad
eps = 0.012; r1 = 1 - eps ** 2; phi_a, phi_s, phi_b = 0.45, 1.12, 1.27       # M_K = c_1 is imposed for normals between phi_a and phi_s
bmod = lambda ph, C: np.sqrt((C * np.cos(ph) + 2 * (1 + np.cos(ph) ** 2))) / np.sin(ph)
def iota1(ph, y): return np.arctan(2 * y / np.sqrt(r1 * r1 - y * y) - np.tan(ph))                 # the other arc at the same height
def Y(ph, om): return np.sin(ph) * np.cbrt(1 + om)
def S(ph, y): ph1 = iota1(ph, y); return ph1, np.cbrt(2 * np.sin(ph1) ** 3 - y ** 3)            # next point of the left arc
def chi(t): f = lambda s: np.where(s > 0, np.exp(-1 / np.maximum(s, 1e-300)), 0.0); t = np.clip(t, 0, 1); return f(t) / (f(t) + f(1 - t))
def curve(C):
    """omega on [phi_a, phi_b] from the invariant curve through the model curve with parameter C"""
    f0 = phi_b + 0.02; g = lambda t: f0 + np.asarray(t)                                      # left arc: normal angle g + eps b, height sin g
    c = lambda t: (g(t) + eps * bmod(g(t), C), np.sin(g(t)))
    # t0 < 0 is the parameter of S(c(0)) (measured by the height)
    p1, y1 = S(*c(0.0)); t0 = np.arcsin(y1) - f0
    t = np.linspace(t0, 0, 401); base = c(t); im = S(*c(t - t0)); X = chi((0 - t) / (-t0) * 1.0)       # X = 0 at t = 0, 1 at t = t0
    ph = base[0] + X * (im[0] - base[0]); y = base[1] + X * (im[1] - base[1]); PH, OM = [], []
    while True:
        PH.append(ph[::-1][:-1]); OM.append((1 - (y / np.sin(ph)) ** 3)[::-1][:-1])
        if ph.max() < phi_a - 0.05: break
        ph, y = S(ph, y)
    PH = np.concatenate(PH); OM = np.concatenate(OM); i = np.argsort(PH); return make_interp_spline(PH[i], OM[i], k=5), PH.min(), PH.max()
def omega(C, sig):
    sp, lo, hi = curve(C); assert lo < phi_a - 0.03 and hi > phi_b, (lo, hi)
    def om(ph):
        ph = np.asarray(ph, float); ct = 1 / np.tan(np.maximum(ph, 1e-9)); top = eps * sig * ct ** 3 * 30; low = eps * 60 * ph ** 2
        a = chi((phi_b - 0.03 - ph) / (phi_b - 0.03 - phi_s)); b = chi((ph - (phi_a - 0.25)) / 0.22)
        inner = sp(np.clip(ph, lo, hi)); return b * (a * inner + (1 - a) * top) + (1 - b) * low
    return om
xg, wg = np.polynomial.legendre.leggauss(400)
def arcs(om):
    ph = np.linspace(0, np.pi / 2, 200001)[1:-1]; o = om(ph); return ph, Y(ph, o), Y(ph, -o)
def scalar(q):
    """the two scalar conditions at the height y1 of the left arc at phi_s"""
    om = omega(*q); ph, yr, yl = arcs(om); ys = np.interp(phi_s, ph, yl); T = np.tan(ph); r = []
    for k in (0, 2):
        v = 0
        for yy in (yr, yl):
            m = yy >= ys; pp, y = ph[m], yy[m]; F = (y ** (k + 1) - ys ** (k + 1)) / (k + 1)
            # int y^k tan dy = -int F sec^2 + boundary: use int (1-y^{k+1}) form to avoid tan at pi/2
            G = (1 - y ** (k + 1)) / (k + 1); v += np.trapezoid(G * (1 + np.tan(pp) ** 2), pp) + G[0] * np.tan(pp[0])
        w = np.sqrt(r1 ** 2 - ys ** 2); r.append((v - (2 * w if k == 0 else 2 * r1 ** 2 * w - 2 * w ** 3 / 3)) / eps ** 2)
    return r
if __name__ == "__main__":
    q = fsolve(scalar, [0.0, 0.5], xtol=1e-11); print("eps", eps, " r_1", r1, " C, sigma =", q, " residual", scalar(q))
    om = omega(*q); ph, yr, yl = arcs(om); o = om(ph); do = np.gradient(o, ph, edge_order=2)
    print("density of the surface area measure s in [%.4f, %.4f] (positive: K convex)" % ((1 + o + np.tan(ph) * do / 3)[50:-50].min(), (1 + o + np.tan(ph) * do / 3)[50:-50].max()), " max|omega| %.4f" % abs(o).max())
    # meridian: x = -int tan dY from the top; right arc x>0, left arc x<0
    def xof(y): dx = np.tan(ph); X = np.zeros_like(y); X[:-1] = np.cumsum((np.diff(y) * .5 * (dx[1:] + dx[:-1]))[::-1])[::-1]; return X
    xr, xl = xof(yr), xof(yl); x = np.concatenate([-xl, xr[::-1]]); y = np.concatenate([yl, yr[::-1]]); x, ii = np.unique(x, return_index=True); y = y[ii]; keep = np.concatenate([[True], np.diff(x) > 1e-13]); fsp = make_interp_spline(x[keep], y[keep] ** 2, k=3)
    L, R = x[keep][0], x[keep][-1]; f2 = lambda t: fsp(t)
    def A(s, h):          # volume of the section with w_1 = s x + h
        g = np.linspace(L, R, 4001); v = f2(g) - (s * g + h) ** 2; pos = np.where(v > 0)[0]; a, b = g[pos[0]], g[pos[-1]]
        from scipy.optimize import brentq
        F = lambda t: f2(t) - (s * t + h) ** 2; a = brentq(F, max(L, a - (g[1] - g[0])), a) if F(max(L, a - (g[1] - g[0]))) < 0 else L; b = brentq(F, b, min(R, b + (g[1] - g[0]))) if F(min(R, b + (g[1] - g[0]))) < 0 else R
        t = .5 * (a + b) + .5 * (b - a) * xg; return np.pi * np.sqrt(1 + s * s) * .5 * (b - a) * np.dot(wg, F(t))
    c2 = 4 * np.pi / 3; c1 = c2 * r1 ** 3; print("c_2 = %.8f  c_1 = %.8f" % (c2, c1)); print("direction angle(u,e)   (c_2 - M_K(u))/(c_2 - c_1)")
    for psi in np.concatenate([[.02, .1, .2], np.linspace(.3, 1.3, 11), [1.4, 1.5, 1.55]]):
        s = 1 / np.tan(psi); m = minimize_scalar(lambda h: -A(s, h), bounds=(-.4 * (1 + s), .4 * (1 + s)), method='bounded', options=dict(xatol=1e-10)); print("   %.3f     %.6f" % (psi, (c2 + m.fun) / (c2 - c1)))
