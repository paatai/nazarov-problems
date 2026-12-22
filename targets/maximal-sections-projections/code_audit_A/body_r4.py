# Curated by Paata Ivanisvili
"""Hostile audit A: independent numerical construction of the body of Theorem 1 and test from the definitions.
Differences from the constructor's program: the invariant curve is found by collocation with Chebyshev polynomials (no
iteration of a fundamental arc); all integrals by Gauss-Legendre panels in the angle of the normal; M_K(u) is the maximum of the
section volume over all parallel hyperplanes; P_K(u) is the volume of the 3-dimensional projection computed from its own support
function (Cauchy's formula is not used)."""
import numpy as np, sys
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq, least_squares, minimize_scalar, fsolve
XG, WG = leggauss(40)
def panels(a, b, n):
    e = np.linspace(a, b, n + 1); m = (e[1:] + e[:-1]) / 2; h = (e[1:] - e[:-1]) / 2
    return (m[:, None] + h[:, None] * XG).ravel(), (h[:, None] * WG).ravel()
step = lambda t: np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, 1 / (1 + np.exp(np.clip(1 / np.clip(t, 1e-9, 1) - 1 / np.clip(1 - t, 1e-9, 1), -700, 700)))))
b0 = lambda th, C: np.sqrt(C * np.cos(th) + 2 * (1 + np.cos(th) ** 2)) / np.sin(th)

class Body:
    def __init__(self, eps, lo, hi, cut, deg=46):           # (A) is imposed for normals in [lo, hi]; cut = width of the cut-offs
        self.eps, self.lo, self.hi, self.cut = eps, lo, hi, cut; self.r = 1 - eps ** 2
        self.a, self.b = lo - cut - 0.03, hi + cut + 0.03; self.deg = deg; self.start = {}
    def curve(self, C):                                      # b(theta) on [a,b] with S_eps(theta,b(theta)) on the graph; normalized at the right end
        e, r, a, b = self.eps, self.r, self.a, self.b; z = lambda t: (2 * t - a - b) / (b - a)
        nodes = (a + b) / 2 + (b - a) / 2 * np.cos(np.pi * (np.arange(3 * self.deg) + .5) / (3 * self.deg))
        def res(c):
            bb = Ch.chebval(z(nodes), c); ph = nodes + e * bb; y = np.sin(nodes)
            ps = np.arctan(2 * y / np.sqrt(r * r - y * y) - np.tan(ph)); th = np.arcsin(np.cbrt(2 * np.sin(ps) ** 3 - y ** 3))
            f = np.where(th >= a, Ch.chebval(z(np.maximum(th, a)), c) - (ps - th) / e, 0.0)
            return np.append(f, 10 * (Ch.chebval(1.0, c) - b0(b, C)))
        c0 = self.start.get("c"); c0 = Ch.chebfit(z(nodes), b0(nodes, C), self.deg) if c0 is None else c0
        s = least_squares(res, c0, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15); self.start["c"] = s.x; self.res = np.abs(s.fun).max()
        return lambda t: Ch.chebval(z(t), s.x)
    def build(self, C, sig):
        e, lo, hi, cut = self.eps, self.lo, self.hi, self.cut; f = self.curve(C)
        t = np.linspace(self.a + 1e-9, self.b - 1e-9, 4001); ph = t + e * f(t)
        def om_eps(p):                                       # solve p = theta + eps b(theta) by Newton
            th = np.interp(p, ph, t)
            for _ in range(4): d = 1e-6; th = np.clip(th - (th + e * f(th) - p) / (1 + e * (f(th + d) - f(th - d)) / (2 * d)), self.a, self.b)
            return 1 - (np.sin(th) / np.sin(p)) ** 3
        self.eta = lambda p: np.where((p > hi) & (p < hi + .35), np.exp(-.02 / np.maximum((p - hi) * (hi + .35 - p), 1e-12)), 0.0)
        def om(p):
            p = np.asarray(p, float); w = np.zeros_like(p); I = (p > lo - cut) & (p < hi + cut)
            w[I] = om_eps(p[I]) * step((p[I] - lo + cut) / cut) * step((hi + cut - p[I]) / cut)
            return w + e * sig * self.eta(p)
        self.om = om; self.C, self.sig = C, sig
        # tables on Gauss panels of [0, pi/2]; X by cumulative integration of -R sin
        brk = [0, lo - cut, lo, hi, hi + cut, hi + .35, np.pi / 2]; P, W = [], []
        for u, v, n in zip(brk[:-1], brk[1:], (6, 24, 40, 24, 24, 6)): p, w = panels(u, v, n); P.append(p); W.append(w)
        self.P, self.W = np.concatenate(P), np.concatenate(W); self.edges = np.concatenate([np.linspace(u, v, n + 1)[:-1] for u, v, n in zip(brk[:-1], brk[1:], (6, 24, 40, 24, 24, 6))] + [[np.pi / 2]])
        o = om(self.P); n40 = len(XG); V = np.linalg.inv(np.polynomial.legendre.legvander(XG, n40 - 1)); D = np.polynomial.legendre.legder(np.eye(n40), axis=0)
        O = o.reshape(-1, n40); co = O @ V.T; half = (self.edges[1:] - self.edges[:-1]) / 2
        do = (np.polynomial.legendre.legval(XG, (co @ D.T).T) / half[:, None]).ravel(); self.o, self.do = o, do
        self.side = {}
        for sg in (1, -1):
            s = 1 + sg * (o + np.tan(self.P) * do / 3); R = s * (1 + sg * o) ** (-2 / 3); g = R * np.sin(self.P)
            tot = (g * self.W).reshape(-1, n40).sum(1); right = np.concatenate([np.cumsum(tot[::-1])[::-1][1:], [0.0]])     # integral from the right edge of the panel to pi/2
            cg = g.reshape(-1, n40) @ V.T; ci = np.polynomial.legendre.legint(cg, axis=1); val = np.polynomial.legendre.legval(1.0, ci.T)[:, None] - np.polynomial.legendre.legval(XG, ci.T)
            x = (right[:, None] + val * half[:, None]).ravel(); self.side[sg] = (x, np.sin(self.P) * np.cbrt(1 + sg * o), s, R)
        self.V = V; return self
    def at(self, tab, p):                                    # barycentric-free evaluation of a table at angles p (Legendre expansion on the panel)
        p = np.atleast_1d(p); k = np.clip(np.searchsorted(self.edges, p, side="right") - 1, 0, len(self.edges) - 2); u = (2 * p - self.edges[k] - self.edges[k + 1]) / (self.edges[k + 1] - self.edges[k])
        co = tab.reshape(-1, len(XG)) @ self.V.T; return np.einsum("ij,ij->i", np.polynomial.legendre.legvander(u, len(XG) - 1), co[k])
    def length_moment(self, y):                              # l(y), I(y)
        L = M = 0
        for sg in (1, -1):
            x, Y, s, R = self.side[sg]; p = brentq(lambda q: self.at(Y, q)[0] - y, .01, np.pi / 2 - 1e-9, xtol=1e-14); L += self.at(x, p)[0]
            q, w = panels(p, np.pi / 2, 60); M += np.sum(w * self.at(Y, q) ** 2 * self.at(R, q) * np.sin(q))
        return L, M
    def F(self, v):
        self.build(*v); y1 = float(np.sin(self.hi) * np.cbrt(1 - self.om(np.array([self.hi]))[0])); L, M = self.length_moment(y1); q = np.sqrt(self.r ** 2 - y1 ** 2)
        return [(L - 2 * q) / self.eps ** 2, (M - 2 * self.r ** 2 * q + 2 * q ** 3 / 3) / self.eps ** 2]
    def section(self, psi, h):                               # volume of the section {<w,v> = s x + h}, s = cot psi
        s = 1 / np.tan(psi); T = 0
        G = {1: lambda p: self.at(self.side[1][1], p) - np.abs(s * self.at(self.side[1][0], p) + h), -1: lambda p: self.at(self.side[-1][1], p) - np.abs(-s * self.at(self.side[-1][0], p) + h)}
        for sg in (1, -1):
            x, Y, _, R = self.side[sg]; p0 = brentq(lambda p: G[sg](p)[0], 1e-6, np.pi / 2 - 1e-9, xtol=1e-14); q, w = panels(p0, np.pi / 2, 60)
            T += np.sum(w * (self.at(Y, q) ** 2 - (sg * s * self.at(x, q) + h) ** 2) * self.at(R, q) * np.sin(q))
        return np.pi * np.sqrt(1 + s * s) * T
    def M(self, psi):
        s = 1 / np.tan(psi); f = lambda h: -self.section(psi, h); w = .2 * (1 + s) * min(1, np.tan(psi) + .3); m = minimize_scalar(f, bounds=(-w, w), method="bounded", options=dict(xatol=1e-10)); return -m.fun, m.x
    def Pr(self, psi):                                       # volume of K|u^perp from its support function p(alpha) = h(phi), cos phi = sin psi cos alpha
        S = np.sin(psi); T = 0
        for al0, al1 in ((0, np.pi / 2), (np.pi / 2, np.pi)):
            al, w = panels(al0, al1, 200); c = S * np.cos(al); ph = np.arccos(c); sg = np.where(c >= 0, 1, -1); p = np.where(c >= 0, ph, np.pi - ph)
            xr = np.where(sg > 0, self.at(self.side[1][0], p), -self.at(self.side[-1][0], p)); Y = np.where(sg > 0, self.at(self.side[1][1], p), self.at(self.side[-1][1], p)); R = np.where(sg > 0, self.at(self.side[1][3], p), self.at(self.side[-1][3], p))
            H = xr * np.cos(ph) + Y * np.sin(ph); q = Y / np.sin(ph); d2 = (S * np.sin(al) / np.sin(ph)) ** 2
            T += np.sum(w * H * (d2 * R + (1 - d2) * q) * q * np.sin(al))
        return 2 * np.pi / 3 * T

def run(eps, lo, hi, cut, guess=(0.0, 6.0), test=None):
    B = Body(eps, lo, hi, cut); v = fsolve(B.F, guess, xtol=1e-11); B.build(*v); k3 = 4 * np.pi / 3; c1 = k3 * B.r ** 3; sR, sL = B.side[1][2], B.side[-1][2]
    y0, y1 = np.sin(lo) * np.cbrt(1 + B.om(np.array([lo]))[0]), np.sin(hi) * np.cbrt(1 - B.om(np.array([hi]))[0])
    print("eps=%.4f, normals in [%.2f, %.2f]: C=%.5f sigma=%.5f, residual of the curve %.1e, of (B),(C) %.1e; density of S_K in [%.4f, %.4f]" % (eps, lo, hi, v[0], v[1], B.res, np.abs(B.F(v)).max(), min(sR.min(), sL.min()), max(sR.max(), sL.max())))
    print("   exact range of |<u,e>|: [%.4f, %.4f];  c_2-c_1 = %.6e" % (y0 / B.r, y1 / B.r, k3 - c1))
    print("   |<u,e>|    (c_2-M_K)/(c_2-c_1)   P_K/c_2 - 1    height of the ends of the maximal section (right, left)")
    for c in (np.concatenate([[.02, .1, .2, .3], np.linspace(y0 / B.r, y1 / B.r, 9), [.93, .96, .98, .995]]) if test is None else test):
        psi = np.arccos(c); m, h = B.M(psi); s = 1 / np.tan(psi); pr = B.Pr(psi)
        e = [brentq(lambda p: (B.at(B.side[g][1], p) - np.abs(g * s * B.at(B.side[g][0], p) + h))[0], 1e-6, np.pi / 2 - 1e-9) for g in (1, -1)]; H = [B.at(B.side[g][1], p)[0] for g, p in zip((1, -1), e)]
        print("   %.4f    %.7f             %+.1e       %.8f %.8f" % (c, (k3 - m) / (k3 - c1), pr / k3 - 1, *H))
    return B, v
if __name__ == "__main__":
    run(0.005, .55, 1.10, .15); run(0.01, .75, 1.05, .2); run(0.0005, .30, 1.21, .12)
