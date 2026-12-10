"""Independent (BP5) test of Radon meridians by Cartesian slicing (Paper 95, version 2: Theorem thm:radon and Sec. 6.7).

Meridian plane: X = distance from the axis, Y = coordinate along the axis; K in R^n is the body of revolution with meridian M
(symmetric in both axes).  For theta = sin(a) e_1 + cos(a) e_n (a = angle from the axis), a point t f + y' of theta^perp,
f = cos(a) e_1 - sin(a) e_n, y' in span(e_2..e_{n-1}), lies in K iff t^2 cos^2 a + |y'|^2 <= w(t sin a)^2, w(Y) = half-width
of M at height Y.  Hence, with Y = t sin a and the first-quadrant boundary parametrised by arcs (X(p), Y(p)),
    V(a) = (2 kappa_{n-2} / sin a) * int_{position angle <= a} (X^2 - Y^2 cot^2 a)^{(n-2)/2} dY,      V(0) = kappa_{n-1} R^{n-1}.
The support function h(a) = max_M (X sin a + Y cos a) is computed by direct maximisation over each arc.  The (BP5)
residual is max_a |h(a) V(a) / (Z kappa_{n-1} R^{n-1}) - 1|.  This formula is not the one used in the paper (eq:section).

Curves (R = 1):
  (E)  ellipses X^2 + Y^2/Z^2 = 1                                          control: residual must vanish;
  (N)  new Radon curves: the arc gamma_1 of {X^2 + Y^2/beta^2 + eps Y^4 = 1} from (1,0) to its self-conjugate point P
       (normal angle + position angle = pi/2), completed by Z*sigma(gamma_1 polar), sigma(X,Y) = (Y,X), Z = |P| p(theta_P);
       eps = 0 must return the ellipse with Z = beta (control of the construction);
  (B)  the curve of Sec. 6.7: support function 1 + A sin^2 + B sin^4 on [0, theta*], A = 0.25, completed by sigma(polar),
       evaluated at the 41 points s = sin a in linspace(0, 1, 41) used for the quoted residuals.
Run: python3 radon_slicing.py > radon_slicing.txt
"""
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar


def kappa(m):
    return math.pi ** (m / 2) / math.gamma(m / 2 + 1)


class Arc:
    """X(p), Y(p), dY/dp on [p0, p1], oriented so that the position angle increases with p."""

    def __init__(self, X, Y, dY, p0, p1):
        self.X, self.Y, self.dY, self.p0, self.p1 = X, Y, dY, p0, p1

    def phi(self, p):
        return math.atan2(self.Y(p), self.X(p))


class Curve:
    def __init__(self, arcs, R, Z, name):
        self.arcs, self.R, self.Z, self.name = arcs, R, Z, name

    def support(self, a):
        d = (math.sin(a), math.cos(a))
        best = -math.inf
        for arc in self.arcs:
            f = lambda p: -(arc.X(p) * d[0] + arc.Y(p) * d[1])
            best = max(best, -f(arc.p0), -f(arc.p1))
            r = minimize_scalar(f, bounds=(arc.p0, arc.p1), method="bounded", options={"xatol": 1e-15, "maxiter": 500})
            best = max(best, -r.fun)
        return best

    def radial(self, phi):
        for arc in self.arcs:
            f0, f1 = arc.phi(arc.p0) - phi, arc.phi(arc.p1) - phi
            if f0 <= 0 <= f1:
                p = arc.p0 if f0 == 0 else arc.p1 if f1 == 0 else brentq(lambda q: arc.phi(q) - phi, arc.p0, arc.p1, xtol=1e-15, rtol=1e-15)
                return math.hypot(arc.X(p), arc.Y(p))
        raise ValueError(phi)

    def section(self, a, n):
        if a == 0:
            return kappa(n - 1) * self.R ** (n - 1)
        sa, ca = math.sin(a), math.cos(a)
        cot2 = (ca / sa) ** 2
        e = (n - 2) / 2
        total = 0.0
        for arc in self.arcs:
            f0, f1 = arc.phi(arc.p0) - a, arc.phi(arc.p1) - a
            if f0 >= 0:
                continue
            pc = arc.p1 if f1 <= 0 else brentq(lambda q: arc.phi(q) - a, arc.p0, arc.p1, xtol=1e-15, rtol=1e-15)
            g = lambda p: max(arc.X(p) ** 2 - arc.Y(p) ** 2 * cot2, 0.0) ** e * arc.dY(p)
            val, err = quad(g, arc.p0, pc, epsabs=0, epsrel=1e-13, limit=400)
            total += val
        return 2 * kappa(n - 2) / sa * total

    def bp5_residual(self, n, avals):
        C = self.Z * kappa(n - 1) * self.R ** (n - 1)
        return max(abs(self.support(a) * self.section(a, n) / C - 1) for a in avals)

    def radon_residual(self, avals):
        return max(abs(self.support(a) * self.radial(a) / (self.R * self.Z) - 1) for a in avals)


def ellipse(Z):
    arc = Arc(lambda t: math.cos(t), lambda t: Z * math.sin(t), lambda t: Z * math.cos(t), 0.0, math.pi / 2)
    return Curve([arc], 1.0, Z, f"ellipse R=1, Z={Z}")


def new_radon(beta, eps):
    """gamma_1 in {X^2 + Y^2/beta^2 + eps Y^4 = 1}, parametrised by Y; completion by Z sigma(gamma_1 polar)."""
    w1 = lambda y: math.sqrt(max(1 - y * y / beta ** 2 - eps * y ** 4, 0.0))
    nang = lambda y: math.atan2(y / beta ** 2 + 2 * eps * y ** 3, w1(y))  # normal angle from the X-axis
    ymax = brentq(lambda y: 1 - y * y / beta ** 2 - eps * y ** 4, 0, 10 * beta)
    yP = brentq(lambda y: nang(y) + math.atan2(y, w1(y)) - math.pi / 2, 1e-12, ymax * (1 - 1e-12), xtol=1e-16, rtol=1e-15)
    thP = nang(yP)

    def support_pt(th):
        y = 0.0 if th <= 0 else brentq(lambda y: nang(y) - th, 0.0, ymax * (1 - 1e-13), xtol=1e-16, rtol=1e-15)
        return w1(y), y

    def p_and_dp(th):
        x, y = support_pt(th)
        return x * math.cos(th) + y * math.sin(th), -x * math.sin(th) + y * math.cos(th)

    pP, _ = p_and_dp(thP)
    Z = math.hypot(w1(yP), yP) * pP
    arc1 = Arc(w1, lambda y: y, lambda y: 1.0, 0.0, yP)

    # completed arc, parameter q = thP - theta' so that the position angle pi/2 - theta' increases with q
    def X2(q):
        th = thP - q
        return Z * math.sin(th) / p_and_dp(th)[0]

    def Y2(q):
        th = thP - q
        return Z * math.cos(th) / p_and_dp(th)[0]

    def dY2(q):
        th = thP - q
        p, dp = p_and_dp(th)
        return -Z * (-math.sin(th) * p - math.cos(th) * dp) / p ** 2

    arc2 = Arc(X2, Y2, dY2, 0.0, thP)
    c = Curve([arc1, arc2], 1.0, Z, f"new Radon curve beta={beta}, eps={eps}")
    c.junction = (w1(yP), yP, X2(0.0), Y2(0.0))
    return c


def blind_curve():
    A, B, ts = 0.25, -0.439767719993, 0.937552451379
    h1 = lambda t: 1 + A * math.sin(t) ** 2 + B * math.sin(t) ** 4
    dh1 = lambda t: 2 * A * math.sin(t) * math.cos(t) + 4 * B * math.sin(t) ** 3 * math.cos(t)
    d2h1 = lambda t: 2 * A * math.cos(2 * t) + B * (12 * math.sin(t) ** 2 * math.cos(t) ** 2 - 4 * math.sin(t) ** 4)
    arc1 = Arc(lambda t: h1(t) * math.cos(t) - dh1(t) * math.sin(t), lambda t: h1(t) * math.sin(t) + dh1(t) * math.cos(t),
               lambda t: (h1(t) + d2h1(t)) * math.cos(t), 0.0, ts)

    def X2(q):
        t = ts - q
        return math.sin(t) / h1(t)

    def Y2(q):
        t = ts - q
        return math.cos(t) / h1(t)

    def dY2(q):
        t = ts - q
        return -(-math.sin(t) * h1(t) - math.cos(t) * dh1(t)) / h1(t) ** 2

    arc2 = Arc(X2, Y2, dY2, 0.0, ts)
    c = Curve([arc1, arc2], 1.0, 1.0, "curve of Sec. 6.7 (A = 0.25)")
    c.junction = (arc1.X(ts), arc1.Y(ts), X2(0.0), Y2(0.0))
    return c


def convex_and_deviation(c, m=4000):
    pts = []
    for arc in c.arcs:
        for p in np.linspace(arc.p0, arc.p1, m):
            pts.append((arc.X(p), arc.Y(p)))
    Q = np.array(pts)
    Pfull = np.vstack([Q, Q[::-1] * [-1, 1], Q * [-1, -1], Q[::-1] * [1, -1]])
    E = np.diff(np.vstack([Pfull, Pfull[:1]]), axis=0)
    E = E[np.hypot(E[:, 0], E[:, 1]) > 1e-14]
    cross = E[:-1, 0] * E[1:, 1] - E[:-1, 1] * E[1:, 0]
    phis = np.arctan2(Q[:, 1], Q[:, 0])
    rho = np.hypot(Q[:, 0], Q[:, 1])
    rho_ell = c.R * c.Z / np.sqrt((c.Z * np.cos(phis)) ** 2 + (c.R * np.sin(phis)) ** 2)
    return bool(np.all(cross > -1e-12)), float(np.max(np.abs(rho / rho_ell - 1)))


def main():
    agrid = [math.pi / 2 * i / 40 for i in range(41)]
    ns = [3, 4, 5, 6, 7, 8]
    print("Slicing test of (BP5): residual max_a |h V / (Z kappa_{n-1} R^{n-1}) - 1| on 41 equally spaced angles a in [0, pi/2]")
    print("\n(E) ellipses (control)")
    for Z in [0.6, 1.0, 1.7]:
        c = ellipse(Z)
        print(f"  {c.name}: planar Radon residual {c.radon_residual(agrid):.2e}; (BP5) residual "
              + ", ".join(f"n={n}: {c.bp5_residual(n, agrid):.1e}" for n in ns))

    print("\n(N) new Radon curves")
    for beta, eps in [(0.8, 0.0), (0.8, 0.5), (1.0, 1.0), (1.3, 0.3)]:
        c = new_radon(beta, eps)
        jx, jy, kx, ky = c.junction
        conv, dev = convex_and_deviation(c)
        print(f"  {c.name}: Z = {c.Z:.12f}; junction mismatch {math.hypot(jx - kx, jy - ky):.1e}; convex: {conv}; "
              f"max |rho/rho_ell - 1| = {dev:.4f}")
        print(f"     planar Radon residual {c.radon_residual(agrid):.2e}")
        print("     (BP5) residual " + ", ".join(f"n={n}: {c.bp5_residual(n, agrid):.4e}" for n in ns))

    print("\n(B) the curve of Sec. 6.7, at s = sin a in linspace(0, 1, 41)")
    c = blind_curve()
    jx, jy, kx, ky = c.junction
    conv, dev = convex_and_deviation(c)
    sgrid = [math.asin(s) for s in np.linspace(0, 1, 41)]
    print(f"  junction mismatch {math.hypot(jx - kx, jy - ky):.1e}; convex: {conv}; max |rho - 1| = {dev:.4f}")
    print(f"  planar Radon residual {c.radon_residual(sgrid):.2e}")
    for n in ns:
        print(f"  n = {n}: (BP5) residual {c.bp5_residual(n, sgrid):.4e}")


if __name__ == "__main__":
    main()
