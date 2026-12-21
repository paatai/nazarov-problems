"""Hostile audit A: Lemma A.5(a) of constructor_A.md in d = 2 on a NON-convex Lipschitz domain (evidence only).

Omega_+ = L-shaped polygon, Omega_- = its exterior, nu = outward normal of Omega_+, chi a smooth rapidly
decaying non-symmetric function.  Claimed (sigma-a.e. y on the boundary, omega_2 = 2 pi):
    Theta_+(y) := int_{Omega_+} K(x-y).grad chi(x) dx =  P(y) - pi chi(y),
    Theta_-(y) := int_{Omega_-} K(x-y).grad chi(x) dx = -P(y) - pi chi(y),
    P(y) := p.v. int_Gamma chi(x) K(x-y).nu(x) dsigma(x).
Theta_+- is integrated numerically in polar coordinates about y (K(x-y) dx = omega dr dtheta), with
Gauss-Legendre in r on each sub-interval of the ray inside Omega_+- (no use of the fundamental theorem of calculus);
P(y) by Gauss-Legendre along the edges.  At a corner with interior angle alpha the constant pi is replaced by
alpha (resp. 2 pi - alpha): the corners are sigma-null, so the lemma is unaffected.
"""
import math

import numpy as np
from numpy.polynomial.legendre import leggauss

V = np.array([(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)], float)  # counterclockwise; (1,1) is reflex
E = [(V[k], V[(k + 1) % len(V)]) for k in range(len(V))]
C0 = np.array([0.9, 0.8])
TAU = 0.9


def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def chi(X):
    X = np.atleast_2d(X)
    q = np.sum((X - C0) ** 2, axis=1) / TAU ** 2
    return np.exp(-q) * (1 + 0.3 * X[:, 0] - 0.2 * X[:, 1])


def grad_chi(X):
    X = np.atleast_2d(X)
    q = np.sum((X - C0) ** 2, axis=1) / TAU ** 2
    g = np.exp(-q)
    lin = 1 + 0.3 * X[:, 0] - 0.2 * X[:, 1]
    gx = g * (-2 * (X[:, 0] - C0[0]) / TAU ** 2 * lin + 0.3)
    gy = g * (-2 * (X[:, 1] - C0[1]) / TAU ** 2 * lin - 0.2)
    return np.stack([gx, gy], axis=1)


def inside(X):
    """Even-odd rule, X of shape (m, 2)."""
    X = np.atleast_2d(X)
    res = np.zeros(len(X), bool)
    for A, B in E:
        cond = (A[1] > X[:, 1]) != (B[1] > X[:, 1])
        with np.errstate(divide="ignore", invalid="ignore"):
            xint = A[0] + (X[:, 1] - A[1]) * (B[0] - A[0]) / (B[1] - A[1])
        res ^= cond & (X[:, 0] < xint)
    return res


def ray_hits(y, w):
    rs = []
    for A, B in E:
        M = np.array([[w[0], A[0] - B[0]], [w[1], A[1] - B[1]]])
        if abs(np.linalg.det(M)) < 1e-14:
            continue
        r, s = np.linalg.solve(M, A - y)
        if r > 1e-10 and -1e-12 <= s <= 1 + 1e-12:
            rs.append(r)
    return sorted(rs)


def theta(y, nth=64, nr=40, rmax=14.0):
    xr, wr = leggauss(nr)
    xt, wt = leggauss(nth)
    angs = sorted({math.atan2(*(P - y)[::-1]) % (2 * math.pi) for P in V if np.linalg.norm(P - y) > 1e-12}
                  | {math.atan2(*(B - A)[::-1]) % math.pi + k * math.pi for A, B in E for k in (0, 1)
                     if abs(cross2(B - A, y - A)) < 1e-12})
    angs = angs + [angs[0] + 2 * math.pi]
    th_p = th_m = 0.0
    for a0, a1 in zip(angs[:-1], angs[1:]):
        for x_, w_ in zip(0.5 * (a1 - a0) * xt + 0.5 * (a1 + a0), 0.5 * (a1 - a0) * wt):
            w = np.array([math.cos(x_), math.sin(x_)])
            rs = [0.0] + ray_hits(y, w) + [rmax]
            for r0, r1 in zip(rs[:-1], rs[1:]):
                if r1 <= r0:
                    continue
                cuts = np.linspace(r0, r1, int(math.ceil((r1 - r0) / 0.5)) + 1)
                val = 0.0
                for c0, c1 in zip(cuts[:-1], cuts[1:]):
                    rr = 0.5 * (c1 - c0) * xr + 0.5 * (c1 + c0)
                    val += 0.5 * (c1 - c0) * (wr @ (grad_chi(y + np.outer(rr, w)) @ w))
                if inside((y + 0.5 * (r0 + r1) * w)[None, :])[0]:
                    th_p += w_ * val
                else:
                    th_m += w_ * val
    return th_p, th_m


def P_of(y, n=64, sub=16):
    x, w = leggauss(n)
    tot = 0.0
    for A, B in E:
        e = B - A
        if abs(cross2(e, y - A)) < 1e-12:
            continue  # (x - y) is tangent on the edge through y
        nu = np.array([e[1], -e[0]]) / np.linalg.norm(e)
        for k in range(sub):
            s = (k + 0.5 * (x + 1)) / sub
            X = A + np.outer(s, e)
            D = X - y
            kern = (D @ nu) / np.sum(D * D, axis=1)
            tot += np.linalg.norm(e) / sub * 0.5 * (w @ (chi(X) * kern))
    return tot


def main():
    cases = [((1.5, 0.0), math.pi, "side"), ((2.0, 0.5), math.pi, "side"), ((1.3, 1.0), math.pi, "side next to reflex corner"),
             ((1.0, 1.6), math.pi, "side next to reflex corner"), ((0.0, 1.2), math.pi, "side"),
             ((2.0, 0.0), math.pi / 2, "convex corner (alpha = pi/2)"), ((1.0, 1.0), 1.5 * math.pi, "reflex corner (alpha = 3pi/2)")]
    worst = 0.0
    for yv, alpha, tag in cases:
        y = np.array(yv)
        tp, tm = theta(y)
        P = P_of(y)
        c = chi(y)[0]
        ep, em = tp - (P - alpha * c), tm - (-P - (2 * math.pi - alpha) * c)
        if alpha == math.pi:
            worst = max(worst, abs(ep), abs(em))
        print(f"y={yv} [{tag}]: chi(y)={c:.10f}  P={P:+.10f}")
        print(f"   Theta_+ = {tp:+.10f}   P - alpha chi(y) = {P - alpha * c:+.10f}   err {ep:.1e}")
        print(f"   Theta_- = {tm:+.10f}  -P - (2pi - alpha) chi(y) = {-P - (2 * math.pi - alpha) * c:+.10f}   err {em:.1e}")
        print(f"   with the side-point constant pi instead: Theta_+ - (P - pi chi) = {tp - (P - math.pi * c):+.3e}")
    print(f"max error of Lemma A.5(a) at side points: {worst:.1e}")


if __name__ == "__main__":
    main()
