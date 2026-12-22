# Curated by Paata Ivanisvili
"""Sanity check (evidence only, not used in the proofs) of the two integral identities
of blind_reconstruction_A.md for O(p)xO(q)-invariant convex bodies that are NOT ellipsoids.

For theta_t = (cos t e, sin t e'), tau_t = (-sin t e, cos t e'), Q = al|y|^2 + be|z|^2,
b_Q(psi) = be s cos(psi) - al r sin(psi) at the boundary point with profile (r,s), normal angle psi:

 (I1)  int_{K, <x,theta>=c} B_Q(x,tau) dx = int_Gamma W(r,s) b_Q(psi) r^{p-1} s^{q-1} dl,
       W = int int  xi eta 1[r cos t xi + s sin t eta >= c]           (spheres S^{p-1}, S^{q-1})
 (I2)  int_{K, <x,theta>>=c} B_Q(x,tau) dx = the same with (r cos t xi + s sin t eta - c)_+.
Also: W >= 0 for c > 0, and the kernel of (I2) is >= 0 for every real c.

Profile used: r^m1 + s^m2 = 1.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

GX, GW = leggauss(400)


def gl(f, a, b):
    x = 0.5 * (b - a) * GX + 0.5 * (a + b)
    return 0.5 * (b - a) * np.sum(GW * f(x))


def sphere_nodes(p, m=1600):
    """nodes xi in [-1,1] and weights of the law of <omega,e> under surface measure of S^{p-1}."""
    if p == 1:
        return np.array([1.0, -1.0]), np.array([1.0, 1.0])
    # xi = cos(a), density |S^{p-2}| sin(a)^{p-2} da, a in (0,pi)
    area = {2: 2.0, 3: 2 * np.pi, 4: 4 * np.pi}[p]
    a = (np.arange(m) + 0.5) * np.pi / m
    return np.cos(a), area * np.sin(a) ** (p - 2) * np.pi / m


def profile(m1, m2, m=6000):
    # r^{m1} = cos^2 v, s^{m2} = sin^2 v
    v = (np.arange(m) + 0.5) * (np.pi / 2) / m
    r = np.cos(v) ** (2 / m1)
    s = np.sin(v) ** (2 / m2)
    dr = (2 / m1) * np.cos(v) ** (2 / m1 - 1) * (-np.sin(v))
    ds = (2 / m2) * np.sin(v) ** (2 / m2 - 1) * np.cos(v)
    dl = np.hypot(dr, ds) * (np.pi / 2) / m
    n1, n2 = m1 * r ** (m1 - 1), m2 * s ** (m2 - 1)
    psi = np.arctan2(n2, n1)
    return r, s, psi, dl


def rhs(p, q, m1, m2, t, c, al, be, plus, nprof=1500, nsph=700):
    r, s, psi, dl = profile(m1, m2, nprof)
    xi, wx = sphere_nodes(p, nsph)
    et, we = sphere_nodes(q, nsph)
    b = be * s * np.cos(psi) - al * r * np.sin(psi)
    tot, wmin = 0.0, np.inf
    X, Y = np.meshgrid(xi, et, indexing="ij")
    WW = wx[:, None] * we[None, :] * X * Y
    for i in range(len(r)):
        g = r[i] * np.cos(t) * X + s[i] * np.sin(t) * Y - c
        k = np.maximum(g, 0) if plus else (g >= 0)
        w = np.sum(WW * k)
        wmin = min(wmin, w)
        tot += w * b[i] * r[i] ** (p - 1) * s[i] ** (q - 1) * dl[i]
    return tot, wmin


def section_moment(p, q, m1, m2, t, c, al, be, n=1500):
    """int_{<x,theta>=c} B_Q(x,tau): integrate over rho (along tau), |y_perp|=u, |z_perp|=v."""
    # x = c theta + rho tau + y_perp + z_perp
    R = 1.5
    rho = (np.arange(n) + 0.5) * 2 * R / n - R
    y1 = c * np.cos(t) - rho * np.sin(t)
    z1 = c * np.sin(t) + rho * np.cos(t)
    B = -al * y1 * np.sin(t) + be * z1 * np.cos(t)
    vol = {0: 1.0, 1: 2.0, 2: np.pi}
    if p == 1 and q == 1:
        ins = (np.abs(y1) ** m1 + np.abs(z1) ** m2 <= 1)
        return np.sum(B * ins) * 2 * R / n
    if q == 1:  # y_perp in R^{p-1}: ball of radius sqrt(r_max^2 - y1^2)
        rm = np.where(np.abs(z1) <= 1, np.maximum(1 - np.minimum(np.abs(z1), 1) ** m2, 0) ** (1 / m1), 0)
        a = np.sqrt(np.maximum(rm ** 2 - y1 ** 2, 0))
        return np.sum(B * vol[p - 1] * a ** (p - 1)) * 2 * R / n
    # p,q >= 2: integrate over |y_perp| = u numerically, z_perp exactly
    u = (np.arange(n) + 0.5) * 1.0 / n
    surf = {1: 2.0, 2: 2 * np.pi}[p - 1]
    tot = 0.0
    for j in range(n):
        rr = np.sqrt(y1[j] ** 2 + u ** 2)
        sm = np.where(rr <= 1, np.maximum(1 - np.minimum(rr, 1) ** m1, 0) ** (1 / m2), 0)
        a = np.sqrt(np.maximum(sm ** 2 - z1[j] ** 2, 0))
        tot += B[j] * np.sum(surf * u ** (p - 2) * vol[q - 1] * a ** (q - 1)) / n
    return tot * 2 * R / n


if __name__ == "__main__":
    al, be = 0.7, 1.9
    print("p q  m1 m2   t     c      section side    boundary side   min W")
    for (p, q, m1, m2) in [(1, 1, 4, 2), (1, 1, 1.5, 3), (2, 1, 4, 2), (3, 1, 1.5, 3), (2, 2, 4, 1.7)]:
        for (t, c) in [(0.4, 0.3), (1.1, 0.55)]:
            L = section_moment(p, q, m1, m2, t, c, al, be, n=40000 if q == 1 else 1500)
            Rr, wm = rhs(p, q, m1, m2, t, c, al, be, False, 4000 if p * q == 1 else 900, 600)
            print(f"I1 {p} {q} {m1} {m2} {t} {c}  {L:.6f}  {Rr:.6f}  {wm:.2e}")
        for (t, c) in [(0.4, 0.2), (1.1, -0.35)]:
            cs = np.linspace(c, 1.45, 121)
            ms = np.array([section_moment(p, q, m1, m2, t, cc, al, be, n=8000 if q == 1 else 300) for cc in cs])
            h = cs[1] - cs[0]
            L = h / 3 * (ms[0] + ms[-1] + 4 * ms[1:-1:2].sum() + 2 * ms[2:-1:2].sum())
            Rr, wm = rhs(p, q, m1, m2, t, c, al, be, True, 4000 if p * q == 1 else 900, 600)
            print(f"I2 {p} {q} {m1} {m2} {t} {c}  {L:.6f}  {Rr:.6f}  {wm:.2e}")
