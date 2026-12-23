"""Curated by Paata Ivanisvili
Numerical example for the theorem in constructor_A.md (not part of the proof): a convex body of revolution in R^4 with P_K constant (the value of the unit ball) and
M_K = c_1 < c_2 on a range of directions. The body is built as in the proof; then M_K is computed from its definition (maximum of the section volume over all translations)
and P_K from Cauchy's formula."""
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import fsolve, minimize_scalar
eps = 0.005; r = 1 - eps ** 2; pa, ps, pb = 0.50, 1.12, 1.27           # M_K = c_1 is imposed for normals with angle between pa and ps
b_C = lambda th, C: np.sqrt(C * np.cos(th) + 2 * (1 + np.cos(th) ** 2)) / np.sin(th)
iota1 = lambda ph, y: np.arctan(2 * y / np.sqrt(r * r - y * y) - np.tan(ph))
def S(ph, y): q = iota1(ph, y); return q, np.cbrt(2 * np.sin(q) ** 3 - y ** 3)
def chi(t):
    f = lambda s: np.where(s > 0, np.exp(-1 / np.maximum(s, 1e-300)), 0.0); t = np.clip(t, 0, 1); return f(t) / (f(t) + f(1 - t))
def curve(C):
    c = lambda t: (pb + .02 + t + eps * b_C(pb + .02 + t, C), np.sin(pb + .02 + t)); q, y1 = S(*c(0.0)); t0 = np.arcsin(y1) - pb - .02
    t = np.linspace(t0, 0, 1201); a, im = c(t), S(*c(t - t0)); X = chi(t / t0); ph, y = a[0] + X * (im[0] - a[0]), a[1] + X * (im[1] - a[1]); P, O = [], []
    while True:
        P.append(ph[1:][::-1]); O.append((1 - (y / np.sin(ph)) ** 3)[1:][::-1])
        if ph.max() < pa - .19: break
        ph, y = S(ph, y)
    P, O = np.concatenate(P), np.concatenate(O); i = np.argsort(P); return make_interp_spline(P[i], O[i], k=5)
def omega(C, sig):
    sp = curve(C); d1 = sp.derivative()
    ph = np.linspace(0, np.pi / 2, 400001); ins = (ph > pa - .18) & (ph < pb + .01); o = np.zeros_like(ph); o[ins] = sp(ph[ins])
    cut = chi((ph - pa + .18) / .17) * chi((pb - ph) / (pb - ps - .02)); bump = np.where((ph > ps + .02) & (ph < 1.5), np.exp(-.06 / np.maximum((ph - ps - .02) * (1.5 - ph), 1e-9)), 0)
    return ph, cut * o + eps * sig * bump
def geometry(ph, o):
    do = np.gradient(o, ph, edge_order=2); T = np.tan(ph); T[-1] = 0; out = []
    for e in (1, -1):
        s = 1 + e * o + e * T * do / 3; R = s * (1 + e * o) ** (-2 / 3); g = R * np.sin(ph); dx = np.diff(ph) * .5 * (g[1:] + g[:-1])
        x = np.concatenate([np.cumsum(dx[::-1])[::-1], [0.0]]); out.append((x, np.sin(ph) * np.cbrt(1 + e * o), s))
    return out                                            # right arc and left arc: distance from the top, height, density of the surface area measure
def scalar(q):
    ph, o = omega(*q); (xr, yr, _), (xl, yl, _) = geometry(ph, o); ys = np.interp(ps, ph, yl); a, b = np.interp(ys, yr, xr), np.interp(ys, yl, xl)
    def I(x, y, X): u = np.linspace(0, X, 20001); v = np.interp(u, x[::-1], y[::-1]) ** 2; return np.trapezoid(v, u)
    w = np.sqrt(r * r - ys * ys); return [(a + b - 2 * w) / eps ** 2, (I(xr, yr, a) + I(xl, yl, b) - 2 * r * r * w + 2 * w ** 3 / 3) / eps ** 2]
if __name__ == "__main__":
    q = fsolve(scalar, [0.0, 8.0], xtol=1e-10); print("eps %.3f  C, sigma = %.4f %.4f  residuals %.1e %.1e" % (eps, *q, *scalar(q)))
    ph, o = omega(*q); (xr, yr, sr), (xl, yl, sl) = geometry(ph, o); print("max|omega| = %.4f ; density of S_K between %.4f and %.4f ; max|s(phi)+s(pi-phi)-2| = %.1e" % (abs(o).max(), min(sr.min(), sl.min()), max(sr.max(), sl.max()), abs(sr + sl - 2).max()))
    x = np.concatenate([-xl[:-1], xr[::-1]]); y2 = np.concatenate([yl[:-1], yr[::-1]]) ** 2
    def A(s, h): v = np.maximum(y2 - (s * x + h) ** 2, 0); return np.pi * np.sqrt(1 + s * s) * np.trapezoid(v, x)
    c2 = 4 * np.pi / 3; c1 = c2 * r ** 3; print("c_2 = %.8f, c_1 = c_2 r^3 = %.8f, c_2-c_1 = %.3e" % (c2, c1, c2 - c1))
    print("imposed: angle(u,e) between %.3f and %.3f" % (np.pi / 2 - np.arcsin(np.interp(ps, ph, yl)), np.pi / 2 - pa)); print("angle(u,e)  (c_2-M_K(u))/(c_2-c_1)   P_K(u)/c_2")
    dens = np.concatenate([sr[:-1], sl[::-1]]); pp = np.concatenate([ph[:-1], np.pi - ph[::-1]]); u_, w_ = np.polynomial.legendre.leggauss(200)
    for psi in (.01, .1, .2, .3, .4, .46, .5, .6, .7, .8, .9, 1.0, 1.05, 1.1, 1.13, 1.2, 1.3, 1.4, 1.5, 1.56):
        s = 1 / np.tan(psi); lo = minimize_scalar(lambda h: -A(s, h), bounds=(-.1 * (1 + s), .1 * (1 + s)), method='bounded', options=dict(xatol=1e-11)); st = slice(None, None, 40)
        # P_K(u) = 1/2 int |<u,nu>| s dsigma over S^3; nu = cos(phi) e + sin(phi) v, <v,v0> = t uniform on [-1,1]
        K = np.array([np.sum(w_ * abs(np.cos(psi) * np.cos(p) + np.sin(psi) * np.sin(p) * u_)) * 2 * np.pi for p in pp[st]]); P = .5 * np.trapezoid(K * dens[st] * np.sin(pp[st]) ** 2, pp[st])
        print("  %.3f       %.6f            %.6f" % (psi, (c2 + lo.fun) / (c2 - c1), P / c2))
