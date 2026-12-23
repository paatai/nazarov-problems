"""Numerical illustration (evidence only): the natural fixed point iterations started at bodies of revolution far from ellipsoids.

(P5)  K -> (IK)^o            h_new = 1/A_K
(P8)  K -> Lambda(IK)        S_new = A_K^{n+1} sigma, solved explicitly for bodies of revolution
(P2)  K -> Pi(Pi K)          formulas (4.2), (4.3) of the report

Every step is renormalised by a dilation.  Printed: sup kappa / inf kappa for kappa(phi) = (x/z) cot(phi) on [0.05, pi/2-0.05], which is 1
exactly for ellipsoids of revolution, and kappa at the right end (not constrained: the problems are GL(n)-invariant).
"""
import sys
import numpy as np
from math import gamma, pi

M = 1200
u = (np.arange(M) + 0.5) / M
phi = (pi / 2) * np.sin(pi * u / 2) ** 2            # graded at both ends
edge = (pi / 2) * np.sin(pi * np.arange(M + 1) / (2 * M)) ** 2
S, C = np.sin(phi), np.cos(phi)

def ball(k): return pi ** (k / 2) / gamma(k / 2 + 1)

GT, GW = np.polynomial.legendre.leggauss(200)
TT = (GT + 1) * pi / 4; TW = GW * pi / 4             # angles t in (0, pi/2), w = cos^2 t

def from_points(x, z):                               # radial function on the grid 'phi' used as polar angle psi
    psi = np.arctan2(x, z); rho = np.hypot(x, z)
    p = np.concatenate(([0.0], psi, [pi / 2])); r = np.concatenate(([z[0]], rho, [x[-1]]))
    return lambda q: np.interp(q, p, r)

def section(x, z, n):
    rho = from_points(x, z)
    w = np.sin(TT) ** (n - 3); w = w * TW; w /= w.sum()
    v = np.cos(TT)[:, None] * S[None, :]             # |omega_n|
    return ball(n - 1) * (w[:, None] * rho(np.arccos(np.clip(v, 0, 1))) ** (n - 1)).sum(0)

def points_from_h(h):                                # support points from the support function (numerically differentiated)
    dh = np.gradient(h, phi, edge_order=2)
    return h * S + dh * C, h * C - dh * S

def step_P5(x, z, n):
    A = section(x, z, n)
    # h = 1/A ; use A'/A computed on the grid
    return points_from_h(1 / A)

def step_P8(x, z, n):
    f = section(x, z, n) ** (n + 1)
    d = np.diff(edge)
    F = (n - 1) * np.cumsum(f * S ** (n - 2) * C * d); F0 = F - 0.5 * (n - 1) * f * S ** (n - 2) * C * d
    xn = F0 ** (1 / (n - 1))
    dz = f * (S / xn) ** (n - 2) * S * d
    zn = np.cumsum(dz[::-1])[::-1] - 0.5 * dz
    return xn, zn

def pi_and_e(n):
    t = np.linspace(0, 1, 4001); dens = np.zeros_like(t)
    th = np.arcsin(t)
    q = np.cumsum(np.concatenate(([0], np.diff(th) * np.cos((th[1:] + th[:-1]) / 2) ** (n - 3))))
    P = q / q[-1]
    e = (1 - t ** 2) ** ((n - 2) / 2) / (n - 2) / (2 * q[-1])
    return (lambda s: np.interp(np.minimum(s, 1), t, P)), (lambda s: np.interp(np.minimum(s, 1), t, e))

def Pi_op(x, z, n, fun):
    Pn, En = fun
    xe = np.concatenate(([0.0], (x[1:] + x[:-1]) / 2, [x[-1]])); ze = np.concatenate(([z[0]], (z[1:] + z[:-1]) / 2, [0.0]))
    dF = np.diff(xe ** (n - 1)); dz = -np.diff(ze)
    K = (C / S)[:, None] * (C / S)[None, :]
    zL = ball(n - 1) * (Pn(K) * dF[None, :]).sum(1)
    xL = 2 * ball(n - 1) * (n - 1) * (En(K) * (x ** (n - 2) * dz)[None, :]).sum(1)
    return xL, zL

def report(name, x, z):
    # window [0.05, pi/2-0.05]: in the outermost cells of the graded grid the finite differences have an O(1/i^2) relative error
    # (i = cell index) that does not decrease with M, so the end cells are not informative
    k = ((x / z) * (C / S))[(phi > 0.05) & (phi < pi / 2 - 0.05)]
    print(f"    {name:10s} sup/inf kappa on [0.05, pi/2-0.05] = {k.max()/k.min():.5f}   kappa(right end) = {k[-1]:.4f}")

if __name__ == "__main__":
    starts = {"superellipse a=b=1.4": (1.4, 1.4, 1.0, 0.8), "a=b=5": (5.0, 5.0, 1.0, 1.7), "a=1.5,b=4": (1.5, 4.0, 1.0, 1.0)}
    for n in (3, 5):
        fun = pi_and_e(n)
        for nm, (a, b, Q, P) in starts.items():
            # profile (x/Q)^a + (z/P)^b = 1: solve tan(phi) = (a x^{a-1}/Q^a)/(b z^{b-1}/P^b) for w = (z/P)^b
            lo, hi = np.full(M, 1e-300), np.ones(M)
            for _ in range(200):
                w = np.where(lo < 1e-3, np.sqrt(lo * hi), (lo + hi) / 2)
                g = np.log(a / Q) + (1 - 1 / a) * np.log1p(-np.minimum(w, 1 - 1e-16)) - np.log(b / P) - (1 - 1 / b) * np.log(w) - np.log(S / C)
                lo, hi = np.where(g > 0, w, lo), np.where(g > 0, hi, w)
            x0, z0 = Q * (1 - w) ** (1 / a), P * w ** (1 / b)
            print(f"n={n}, start {nm}"); report("start", x0, z0)
            for name, step in (("P5", lambda x, z: step_P5(x, z, n)), ("P8", lambda x, z: step_P8(x, z, n)),
                               ("P2", lambda x, z: Pi_op(*Pi_op(x, z, n, fun), n, fun))):
                x, z = x0.copy(), z0.copy()
                for j in range(40):
                    x, z = step(x, z); c = x[-1]; x, z = x / c, z / c
                report(name + " x40", x, z)
