"""Auditor 2: independent implementation of the construction of Theorem C for several fold heights a.

Solve X = TX (Section 6.2) by Picard iteration on a grid adapted to the fold (a, a+eta]:
  TX = Phi_-(y, R_X, E_X) on the fold, Phi_+(y, R_X, E_X) above it, X = 0 on [0, a];
  Theta(y,z) = int_0^{pi/2} 2 sin^2(phi) dphi / sqrt(R(z)^2 + (y^2-z^2) sin^2(phi) X(z)^2)   (v = sin^2 phi).
Then check, without the Abel identity:
  (a) P(s) = 4 int_0^{pi/2} sqrt(R(s sin t)^2 + s^2 cos^2 t R'(s sin t)^2) dt  for 400 values of s in (0,1];
  (b) perimeters of a few random central sections as lengths of inscribed polygons in R^3;
  (c) a perturbed profile (steep slope times 1.5) is far from constant perimeter;
  (d) the bounds of Theorem C (ii), (iv) and min (zR)' < 0;
  (e) eta_0(a) allowed by (6.2).
"""
import math
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss

xv, wv = leggauss(16)
phis = (xv + 1) * math.pi / 4
wphi = wv * math.pi / 4
S2 = np.sin(phis) ** 2
xg, wg = leggauss(3)


def solve(a, eta, Nf, Nr, iters=60, slope_scale=1.0):
    edges = np.concatenate([np.linspace(a, a + eta, Nf + 1), np.linspace(a + eta, 1.0, Nr + 1)[1:]])
    hcell = np.diff(edges)
    mid = (edges[:-1] + edges[1:]) / 2
    nf = Nf
    X = np.concatenate([np.full(Nf, -2.0 / a), np.zeros(Nr)])
    for it in range(iters):
        Redge = np.concatenate([[1.0], 1.0 + np.cumsum(X * hcell)])
        Rmid = Redge[:-1] + X * hcell / 2
        E = np.zeros_like(mid)
        for m in range(len(mid)):
            y = mid[m]
            # full cells j < m and half cell [edges[m], y]
            lo = np.concatenate([edges[:m], [edges[m]]])
            hi = np.concatenate([edges[1:m + 1], [y]])
            Xc = np.concatenate([X[:m], [X[m]]])
            Rlo = np.concatenate([Redge[:m], [Redge[m]]])
            z = (lo[:, None] + hi[:, None]) / 2 + (hi[:, None] - lo[:, None]) / 2 * xg[None, :]
            wz = (hi[:, None] - lo[:, None]) / 2 * wg[None, :]
            Rz = Rlo[:, None] + Xc[:, None] * (z - lo[:, None])
            xi = y * y - z * z
            den = Rz[:, :, None] ** 2 + xi[:, :, None] * S2[None, None, :] * (Xc[:, None, None] ** 2)
            Th = (2 * S2 * wphi / np.sqrt(den)).sum(axis=2)
            dTh = -(2 * S2 * wphi * y * S2 * (Xc[:, None, None] ** 2) / den ** 1.5).sum(axis=2)
            X2 = (Xc ** 2)[:, None]
            E[m] = (wz * X2 * Th).sum() / math.pi + y / math.pi * (wz * X2 * dTh).sum()
        x = 2 * mid * E / Rmid
        root = np.sqrt(1 - x)
        Xm = Rmid / mid * (-1 - root)
        Xp = -2 * E / (1 + root)
        Xn = np.concatenate([Xm[:nf] * slope_scale, Xp[nf:]])
        diff = np.max(np.abs(Xn - X))
        X = Xn
        if diff < 1e-14:
            break
    Redge = np.concatenate([[1.0], 1.0 + np.cumsum(X * hcell)])
    return edges, X, Redge, diff, it


def Rfun(z, edges, X, Redge, a):
    z = np.abs(z)
    out = np.ones_like(z)
    j = np.clip(np.searchsorted(edges, z, side="right") - 1, 0, len(X) - 1)
    inside = z > a
    out[inside] = Redge[j[inside]] + X[j[inside]] * (z[inside] - edges[j[inside]])
    der = np.zeros_like(z)
    der[inside] = X[j[inside]]
    return out, der


def perimeter_1d(s, edges, X, Redge, a, ng=6):
    br = [0.0] + [math.asin(e / s) for e in edges if e < s] + [math.pi / 2]
    br = np.unique(br)
    xq, wq = leggauss(ng)
    tot = 0.0
    for t0, t1 in zip(br[:-1], br[1:]):
        t = (t0 + t1) / 2 + (t1 - t0) / 2 * xq
        z = s * np.sin(t)
        R, dR = Rfun(z, edges, X, Redge, a)
        tot += ((t1 - t0) / 2 * wq * np.sqrt(R ** 2 + (s * np.cos(t) * dR) ** 2)).sum()
    return 4 * tot


def perimeter_3d(u, edges, X, Redge, a, M):
    u = u / np.linalg.norm(u)
    th = np.cross(u, [0.3, 0.5, 0.7]); th /= np.linalg.norm(th)
    ta = np.cross(u, th)
    t = 2 * np.pi * np.arange(M + 1) / M
    pts = np.cos(t)[:, None] * th[None, :] + np.sin(t)[:, None] * ta[None, :]
    R, _ = Rfun(pts[:, 2], edges, X, Redge, a)
    P = R[:, None] * pts
    return np.linalg.norm(np.diff(P, axis=0), axis=1).sum()


def eta0(a):
    P = 1 + 2 / a; c = P * P * (1 + 3 * P * P); D = 8 * c
    return min(0.5 / (P + D), 1 / D, 1 / (256 * c), 1 / ((8 * c + 2 * P) / a + 2 / a ** 2)), P, c, D


cases = [(0.25, 0.01), (0.5, 0.01), (0.75, 0.01), (0.9, 0.005), (0.5, 0.05)]
if len(sys.argv) > 1:
    cases = [(float(sys.argv[1]), float(sys.argv[2]))]
rng = np.random.default_rng(2026)
for a, eta in cases:
    e0, P, c, D = eta0(a)
    edges, X, Redge, diff, it = solve(a, eta, 40, 400)
    ss = np.linspace(1e-3, 1.0, 400)
    dev = max(abs(perimeter_1d(s, edges, X, Redge, a) - 2 * math.pi) for s in ss)
    edges2, X2, Redge2, diff2, it2 = solve(a, eta, 80, 800)
    dev2 = max(abs(perimeter_1d(s, edges2, X2, Redge2, a) - 2 * math.pi) for s in ss)
    nf = 80
    fold = X2[:nf]
    smooth = X2[nf:]
    zm = (edges2[:-1] + edges2[1:]) / 2
    Rm = Redge2[:-1] + X2 * np.diff(edges2) / 2
    zRp = Rm + zm * X2
    print("== a = %.3f, eta = %.4f  [eta_0(a) from (6.2) = %.3e; P = %.4f, c_a = %.4g, D_a = %.4g]" % (a, eta, e0, P, c, D))
    print("   Picard: converged to %.1e after %d iterations (fine grid: %.1e, %d)" % (diff, it + 1, diff2, it2 + 1))
    print("   max_s |P(s) - 2 pi| over 400 s: %.2e (grid 40+400), %.2e (grid 80+800), ratio %.1f" % (dev, dev2, dev / dev2))
    print("   fold: max |R' + 2/a| = %.4f (<= 1 required); above fold: max |R'| = %.4f, D_a eta = %.3g"
          % (np.max(np.abs(fold + 2 / a)), np.max(np.abs(smooth)), D * eta))
    print("   min R = %.5f (1 - (P+D_a) eta = %.4g); max R = %.6f; min (zR)' on fold = %.4f; max |grad rho|/min rho ~ %.4f (2 sqrt(1-a^2)/a = %.4f)"
          % (Redge2.min(), 1 - (P + D) * eta, Redge2.max(), zRp[:nf].min(),
             np.max(np.abs(X2) * np.sqrt(1 - zm ** 2)) / Redge2.min(), 2 * math.sqrt(1 - a * a) / a))
    worst3 = 0.0
    for _ in range(6):
        u = rng.normal(size=3)
        worst3 = max(worst3, abs(perimeter_3d(u, edges2, X2, Redge2, a, 400000) - 2 * math.pi))
    print("   3D inscribed polygons (6 random planes, 4e5 vertices): worst |per - 2 pi| = %.2e" % worst3)
    edges3, X3, Redge3, _, _ = solve(a, eta, 40, 400, slope_scale=1.5)
    dev3 = max(abs(perimeter_1d(s, edges3, X3, Redge3, a) - 2 * math.pi) for s in ss)
    print("   control: steep slope scaled by 1.5 gives max_s |P(s) - 2 pi| = %.2e" % dev3)
