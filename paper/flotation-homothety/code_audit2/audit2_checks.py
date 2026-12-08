"""Independent numerical checks for paper audit 2 (evidence only; written from scratch, no code shared with code/).

Part A  non-Radon trigonometric body: Phi_lambda from cap areas (Green's formula), Phi_0, Psi_2 in three forms,
        h^3 l''(0)/12 by finite differences, Proposition 2.6(a), Lemma 4.1, Remark 6.2.
Part B  the Radon body of Example 4.5 with a C^infinity bump g: Phi_0 = 1 with h_K computed by maximisation,
        conjugacy x** = -x, c^4 k(x) k(x*) = 1 with k = det(p',p'')/det(p,p')^3 by 5-point differences,
        Lemma 4.2(iii), Lemma 4.2(v), Remark 4.3, and (Phi_lambda - Phi_0)/lambda^2 -> Psi_2.
Part C  Remark 6.1: multipliers mu_k(alpha) near alpha = pi/2.
Part D  Proposition 2.3 on symmetric polygons, with a non-symmetric control.
"""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from numpy.polynomial.legendre import leggauss

np.set_printoptions(linewidth=150)
XG, WG = leggauss(40)
TWO_PI = 2 * np.pi


def e(t):
    return np.array([np.cos(t), np.sin(t)])


def ep(t):
    return np.array([-np.sin(t), np.cos(t)])


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def integrate(f, a, b, nsub=None):
    """composite 40-point Gauss-Legendre on [a,b], sub-intervals of length <= pi/32."""
    if nsub is None:
        nsub = max(1, int(np.ceil(abs(b - a) / (np.pi / 32))))
    edges = np.linspace(a, b, nsub + 1)
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        x = 0.5 * (hi - lo) * XG + 0.5 * (hi + lo)
        tot += 0.5 * (hi - lo) * np.sum(WG * f(x))
    return tot


# ----------------------------------------------------------------------------------------------- Part A
class Trig:
    def __init__(self, coef):
        self.coef = coef

    def h(self, t, d=0):
        t = np.asarray(t, float)
        out = np.zeros_like(t)
        for k, a, b in self.coef:
            c, s = np.cos(k * t), np.sin(k * t)
            out = out + [a * c + b * s, k * (-a * s + b * c), -k * k * (a * c + b * s)][d]
        return out

    def r(self, t):
        return self.h(t) + self.h(t, 2)

    def x(self, b):
        return float(self.h(b)) * e(b) + float(self.h(b, 1)) * ep(b)

    def area(self):
        t = np.linspace(0, TWO_PI, 4096, endpoint=False)
        return 0.5 * np.mean(self.h(t) * self.r(t)) * TWO_PI

    def ends(self, th, u):
        G = lambda b: self.x(b) @ e(th) - u
        bp = brentq(G, th, th + np.pi, xtol=1e-15, rtol=1e-15, maxiter=500)
        bm = brentq(G, th - np.pi, th, xtol=1e-15, rtol=1e-15, maxiter=500)
        return bp, bm

    def cap(self, th, t):
        bp, bm = self.ends(th, t)
        return 0.5 * integrate(lambda b: self.h(b) * self.r(b), bm, bp) + 0.5 * det(self.x(bp), self.x(bm))

    def ell(self, th, u):
        bp, bm = self.ends(th, u)
        return np.linalg.norm(self.x(bp) - self.x(bm))

    def phi(self, b):
        return b + np.arctan(float(self.h(b, 1)) / float(self.h(b)))

    def psi(self, th):
        return brentq(lambda b: self.phi(b) - th - np.pi / 2, th, th + np.pi, xtol=1e-15, rtol=1e-15)

    def Phi0(self, th):
        return float(self.h(th)) * np.linalg.norm(self.x(self.psi(th)))

    def Phi(self, th, lam, AK):
        return (0.5 * AK - self.cap(th, lam * float(self.h(th)))) / (2 * lam)

    def Psi2(self, th):
        p = self.psi(th)
        return -float(self.h(th)) ** 3 / (6 * float(self.r(p)) * np.sin(p - th) ** 3)


def part_A(out):
    out.append("=== Part A: non-Radon body h = 1 + 0.05 cos2t + 0.02 cos4t + 0.01 sin6t ===")
    K = Trig([(0, 1.0, 0.0), (2, 0.05, 0.0), (4, 0.02, 0.0), (6, 0.0, 0.01)])
    tt = np.linspace(0, TWO_PI, 20001)
    rmin, rmax = K.r(tt).min(), K.r(tt).max()
    hmin, hmax = K.h(tt).min(), K.h(tt).max()
    AK = K.area()
    out.append(f"min r = {rmin:.6f}, max r = {rmax:.6f}, min h = {hmin:.6f}, max h = {hmax:.6f}, |K| = {AK:.15f}")
    # Phi_0 is not constant: the body is not Radon
    th_grid = np.linspace(0.0, np.pi, 61)[:-1]
    F = np.array([K.Phi0(t) for t in th_grid])
    out.append(f"Phi_0 ranges over [{F.min():.6f}, {F.max():.6f}] (not a Radon body)")
    # Psi_2: three forms + finite-difference h^3 l''(0)/12
    out.append("theta   Psi2(3.3)        -F^3/(6(r h^3)opsi)  -F^3 k(y)/6       h^3 l''(0)/12 (FD, u=1e-3)")
    maxdiff = 0
    for th in (0.1, 0.7, 1.3, 2.0, 2.9):
        p = K.psi(th)
        Fv = K.Phi0(th)
        f1 = K.Psi2(th)
        f2 = -Fv ** 3 / (6 * float(K.r(p)) * float(K.h(p)) ** 3)
        y = K.x(p)
        kappa_y = 1 / float(K.r(p))
        hpt_y = y @ e(p)
        f3 = -Fv ** 3 * (kappa_y / hpt_y ** 3) / 6
        u = 1e-3
        l0, l1 = K.ell(th, 0.0), K.ell(th, u)
        lm1 = K.ell(th, -u)
        f4 = float(K.h(th)) ** 3 * (l1 - 2 * l0 + lm1) / u ** 2 / 12
        maxdiff = max(maxdiff, abs(f1 - f2), abs(f1 - f3))
        out.append(f"{th:4.1f}  {f1:.12f}  {f2:.12f}     {f3:.12f}   {f4:.9f}")
    out.append(f"max difference between the three closed forms: {maxdiff:.2e}")
    # expansion
    out.append("(Phi_lam - Phi_0)/lam^2 from cap areas, lam = 0.2, 0.1, 0.05, 0.025, 0.0125; Richardson; Psi2")
    for th in (0.1, 0.7, 1.3, 2.0, 2.9):
        P0 = K.Phi0(th)
        R = [(K.Phi(th, lam, AK) - P0) / lam ** 2 for lam in (0.2, 0.1, 0.05, 0.025, 0.0125)]
        rich = (4 * R[-1] - R[-2]) / 3
        out.append(f"  th={th}: " + " ".join(f"{v:.9f}" for v in R) + f" | Rich {rich:.9f} | Psi2 {K.Psi2(th):.9f}"
                   + f" | err {abs(rich - K.Psi2(th)):.1e}")
    # Proposition 2.6(a)
    worst_lo, worst_hi = np.inf, -np.inf
    for lam in (0.05, 0.2, 0.5, 0.8, 0.999):
        for th in th_grid[::3]:
            P0 = K.Phi0(th)
            Pl = K.Phi(th, lam, AK)
            worst_lo = min(worst_lo, P0 - Pl)
            worst_hi = max(worst_hi, (P0 - Pl) / (lam / 2 * P0))
    out.append(f"Prop 2.6(a): min(Phi_0-Phi_lam) = {worst_lo:.3e} (>=0), max (Phi_0-Phi_lam)/((lam/2)Phi_0) = {worst_hi:.4f} (<=1)")
    # Lemma 4.1 and Remark 6.2
    Fpsi = np.array([K.Phi0(K.psi(t)) for t in th_grid])
    d = 1e-5
    Fp = np.array([(K.Phi0(t + d) - K.Phi0(t - d)) / (2 * d) for t in th_grid])
    r_, R_ = hmin, hmax
    g0 = np.arccos(r_ / R_)
    c1 = np.sin(2 * g0) / (2 * g0)
    L = R_ ** 2 / (rmin * r_)
    Cstar = R_ * rmax * L ** 2 / (2 * c1 ** 2 * r_ ** 4)
    D = F - Fpsi
    ok = Fp ** 2 > 1e-10
    out.append(f"Lemma 4.1: min(F - F o psi) = {D.min():.3e} (>=0, zero where F'=0); "
               f"Remark 6.2: max (F-Fopsi)/F'^2 = {np.max(D[ok] / Fp[ok] ** 2):.4f} <= C_* = {Cstar:.2f}")


# ----------------------------------------------------------------------------------------------- Part B
A_, B_ = np.pi / 8, 3 * np.pi / 8


def bump(s, d=0):
    s = np.atleast_1d(np.asarray(s, float))
    out = np.zeros_like(s)
    m = (s > A_) & (s < B_)
    w = (s[m] - A_) * (B_ - s[m])
    w1 = A_ + B_ - 2 * s[m]
    w2 = -2.0
    g = np.exp(-1.0 / w)
    f1 = w1 / w ** 2
    f2 = w2 / w ** 2 - 2 * w1 ** 2 / w ** 3
    out[m] = [g, g * f1, g * (f1 ** 2 + f2)][d]
    return out


GMAX = float(bump(np.pi / 4)[0])
ss = np.linspace(0, np.pi / 2, 200001)
GN = np.abs(bump(ss)).max() / GMAX
GGN = np.abs(bump(ss) + bump(ss, 2)).max() / GMAX
EPS = 0.45 / max(GN, GGN)


def h1(s, d=0):
    v = EPS * bump(s, d) / GMAX
    return (1.0 + v) if d == 0 else v


class RadonBump:
    """closed boundary p(tau): x1 on [0,pi/2), z = e'/h1 on [pi/2,pi), then -x1, -z (Example 4.5)."""

    def piece(self, tau):
        q = int(np.floor(tau / (np.pi / 2))) % 4
        sig = tau - np.floor(tau / (np.pi / 2)) * (np.pi / 2)
        return q, sig

    def p(self, tau):
        q, s = self.piece(tau)
        H, H1 = float(h1(s)[0]), float(h1(s, 1)[0])
        x1 = H * e(s) + H1 * ep(s)
        z = ep(s) / H
        return [x1, z, -x1, -z][q]

    def dpp(self, tau, d=1e-3):
        """5-point first and second derivatives of p (the parametrisation is C^infinity: unit-speed unit circle
        near every junction)."""
        P = [self.p(tau + k * d) for k in (-2, -1, 0, 1, 2)]
        d1 = (P[0] - 8 * P[1] + 8 * P[3] - P[4]) / (12 * d)
        d2 = (-P[0] + 16 * P[1] - 30 * P[2] + 16 * P[3] - P[4]) / (12 * d * d)
        return d1, d2

    def k_ca(self, tau):
        d1, d2 = self.dpp(tau)
        return det(d1, d2) / det(self.p(tau), d1) ** 3

    def radius(self, tau):
        d1, d2 = self.dpp(tau)
        return np.linalg.norm(d1) ** 3 / det(d1, d2)

    def normal_angle(self, tau):
        d1, _ = self.dpp(tau)
        return np.arctan2(d1[1], d1[0]) - np.pi / 2

    def Theta(self, tau):
        """lifted polar angle of p(tau): n*pi/2 + phi_1(s) on the x_1 pieces, n*pi/2 + s on the z pieces."""
        n = np.floor(tau / (np.pi / 2))
        s = tau - n * (np.pi / 2)
        if int(n) % 2 == 0:
            return n * (np.pi / 2) + s + np.arctan(float(h1(s, 1)[0]) / float(h1(s)[0]))
        return n * (np.pi / 2) + s

    def tau_of_angle(self, phi):
        return brentq(lambda t: self.Theta(t) - phi, phi - 1.0, phi + 1.0, xtol=1e-15, rtol=1e-15, maxiter=500)

    def area(self):
        """|K| = (1/2) * 2 * (int h1 r1 + int det(z,z')), det(z,z') = 1/h1^2."""
        I1 = integrate(lambda s: h1(s) * (h1(s) + h1(s, 2)), 0, np.pi / 2, nsub=64)
        I2 = integrate(lambda s: 1 / h1(s) ** 2, 0, np.pi / 2, nsub=64)
        return I1 + I2

    def detpp(self, tau_arr):
        out = np.empty_like(tau_arr)
        for i, t in enumerate(tau_arr):
            q, s = self.piece(t)
            H = float(h1(s)[0])
            out[i] = H * (H + float(h1(s, 2)[0])) if q in (0, 2) else 1 / H ** 2
        return out

    def support(self, th):
        """h_K(theta) by maximisation of <p(tau), e(theta)> (grid + bounded refinement)."""
        grid = np.linspace(th - 1.2, th + 1.2, 241)
        vals = np.array([self.p(t) @ e(th) for t in grid])
        t0 = grid[np.argmax(vals)]
        res = minimize_scalar(lambda t: -(self.p(t) @ e(th)), bounds=(t0 - 0.02, t0 + 0.02), method='bounded',
                              options={'xatol': 1e-13})
        return -res.fun, res.x

    def ends(self, th, u, tmax):
        G = lambda t: self.p(t) @ e(th) - u
        tp = brentq(G, tmax, tmax + np.pi, xtol=1e-15, rtol=1e-15, maxiter=500)
        tm = brentq(G, tmax - np.pi, tmax, xtol=1e-15, rtol=1e-15, maxiter=500)
        return tp, tm

    def cap(self, th, t, tmax):
        tp, tm = self.ends(th, t, tmax)
        # split at junctions k*pi/2 so that each GL panel lies in one piece
        cuts = [tm] + [k * np.pi / 2 for k in range(int(np.ceil(tm / (np.pi / 2))), int(np.floor(tp / (np.pi / 2))) + 1)
                       if tm < k * np.pi / 2 < tp] + [tp]
        I = sum(integrate(self.detpp, a, b) for a, b in zip(cuts[:-1], cuts[1:]))
        return 0.5 * I + 0.5 * det(self.p(tp), self.p(tm))

    def ell(self, th, u, tmax):
        tp, tm = self.ends(th, u, tmax)
        return np.linalg.norm(self.p(tp) - self.p(tm))


def part_B(out):
    K = RadonBump()
    out.append("")
    out.append("=== Part B: Example 4.5 with g = normalised C^infinity bump on [pi/8, 3pi/8] ===")
    out.append(f"||g|| = {GN:.4f}, ||g+g''|| = {GGN:.4f}, eps = 0.45/max = {EPS:.6f} (so eps||g||, eps||g+g''|| < 1/2)")
    sgrid = np.linspace(0, np.pi / 2, 20001)
    r1 = h1(sgrid) + h1(sgrid, 2)
    out.append(f"min r_1 = {r1.min():.6f}, max r_1 = {r1.max():.6f}")
    AK = K.area()
    out.append(f"|K| = {AK:.15f}")
    # Phi_0 = h_K(theta) rho(theta+pi/2), h_K by maximisation, rho from the polar angle
    ths = np.linspace(0.02, np.pi - 0.02, 37)
    phi0 = []
    for th in ths:
        hK, _ = K.support(th)
        rho = np.linalg.norm(K.p(K.tau_of_angle(th + np.pi / 2)))
        phi0.append(hK * rho)
    phi0 = np.array(phi0)
    out.append(f"max |h_K(theta) rho(theta+pi/2) - 1| over 37 angles in [0,pi] = {np.abs(phi0 - 1).max():.2e}")
    # conjugacy and centro-affine curvature
    taus = np.linspace(0.013, TWO_PI - 0.013, 73)
    worst_k, worst_inv, worst_r = 0.0, 0.0, 0.0
    ks = []
    for t in taus:
        d1, _ = K.dpp(t)
        a = np.arctan2(d1[1], d1[0])
        Th = K.Theta(t)
        a = a + TWO_PI * np.round((Th + np.pi / 2 - a) / TWO_PI)  # lift into (Theta, Theta+pi)
        ts = K.tau_of_angle(a)  # conjugate x*
        d1s, _ = K.dpp(ts)
        a2 = np.arctan2(d1s[1], d1s[0])
        Ths = K.Theta(ts)
        a2 = a2 + TWO_PI * np.round((Ths + np.pi / 2 - a2) / TWO_PI)
        tss = K.tau_of_angle(a2)  # x**
        worst_inv = max(worst_inv, np.linalg.norm(K.p(tss) + K.p(t)))
        kx, kxs = K.k_ca(t), K.k_ca(ts)
        ks.append(kx)
        worst_k = max(worst_k, abs(kx * kxs - 1))
        # Lemma 4.2(iii): r(theta) r(psi(theta)) = c |x|^3 / h^3, theta = normal angle at x = p(t)
        nu = K.normal_angle(t)
        x = K.p(t)
        hval = x @ e(nu)
        lhs = K.radius(t) * K.radius(ts)
        worst_r = max(worst_r, abs(lhs / (np.linalg.norm(x) ** 3 / hval ** 3) - 1))
    ks = np.array(ks)
    out.append(f"x** = -x: max |x** + x| = {worst_inv:.2e} (73 points)")
    out.append(f"c^4 k(x) k(x*) = 1 (c = 1, k = det(p',p'')/det(p,p')^3 by 5-point differences): max error {worst_k:.2e}")
    out.append(f"k ranges over [{ks.min():.6f}, {ks.max():.6f}] (not constant: not an ellipse)")
    out.append(f"Lemma 4.2(iii) r(theta) r(psi(theta)) = c|x|^3/h^3: max relative error {worst_r:.2e}")
    # Psi_2 relations and expansion at normal angles theta
    out.append("theta   h^3 l''(0)/12 (FD)  -q/(6c)          Psi2(psi) (FD)   -c^3/(6q)        (Phi_l-Phi_0)/l^2, l=.1,.05,.025,.0125 ; Richardson")
    obst = []
    for th in (0.3, 0.6, 0.9, 1.2, 1.9, 2.5):
        hK, tmax = K.support(th)
        u = 1e-3
        l0, l1, lm = K.ell(th, 0, tmax), K.ell(th, u, tmax), K.ell(th, -u, tmax)
        P2 = hK ** 3 * (l1 - 2 * l0 + lm) / u ** 2 / 12
        q = K.radius(tmax) * hK ** 3
        # psi(theta): normal angle at y(theta) = p(tau_of_angle(theta + pi/2))
        ty = K.tau_of_angle(th + np.pi / 2)
        ps = K.normal_angle(ty)
        ps = ps + TWO_PI * np.round((th + np.pi / 2 - ps) / TWO_PI)
        hK2, tmax2 = K.support(ps)
        l0b, l1b, lmb = K.ell(ps, 0, tmax2), K.ell(ps, u, tmax2), K.ell(ps, -u, tmax2)
        P2psi = hK2 ** 3 * (l1b - 2 * l0b + lmb) / u ** 2 / 12
        obst.append(P2 - P2psi)
        R = []
        for lam in (0.1, 0.05, 0.025, 0.0125):
            Phil = (0.5 * AK - K.cap(th, lam * hK, tmax)) / (2 * lam)
            R.append((Phil - 1.0) / lam ** 2)
        rich = (4 * R[-1] - R[-2]) / 3
        out.append(f"{th:4.1f}  {P2:.9f}       {-q / 6:.9f}     {P2psi:.9f}     {-1 / (6 * q):.9f}     "
                   + " ".join(f"{v:.7f}" for v in R) + f" ; {rich:.7f}")
    out.append(f"obstruction Psi2 - Psi2 o psi at these angles: " + " ".join(f"{v:+.4f}" for v in obst))


# ----------------------------------------------------------------------------------------------- Part C
def part_C(out):
    out.append("")
    out.append("=== Part C: Remark 6.1, mu_k(alpha) = cos a - sin(k a)/(k sin a), alpha = pi/2 - beta ===")
    worst2, worst0 = 0.0, 0.0
    for k in range(2, 403, 2):
        for beta in np.geomspace(1e-4, 1.0 / k, 60):
            a = np.pi / 2 - beta
            mu = np.cos(a) - np.sin(k * a) / (k * np.sin(a))
            if k % 4 == 2:
                worst2 = max(worst2, abs(mu - (k * k - 4) * beta ** 3 / 6) / (k ** 4 * beta ** 5))
            else:
                worst0 = max(worst0, abs(mu - 2 * beta) / (k ** 2 * beta ** 3))
    out.append(f"k = 2 mod 4, k <= 402, k beta <= 1: max |mu_k - (k^2-4)beta^3/6| / (k^4 beta^5) = {worst2:.4f}")
    out.append(f"k = 0 mod 4, k <= 400, k beta <= 1: max |mu_k - 2 beta| / (k^2 beta^3) = {worst0:.4f}")
    for beta in (0.1, 0.03, 0.01):
        a = np.pi / 2 - beta
        mu6 = np.cos(a) - np.sin(6 * a) / (6 * np.sin(a))
        cmin = min((np.cos(a) - np.sin(k * a) / (k * np.sin(a))) ** 2 for k in range(4, 4001, 2))
        D = (a - np.sin(a) * np.cos(a)) / np.pi
        out.append(f"beta={beta}: mu_6^2/((256/9)beta^6) = {mu6 ** 2 / (256 / 9 * beta ** 6):.6f}; "
                   f"c(alpha) (k<=4000) = {cmin:.3e} <= mu_6^2 = {mu6 ** 2:.3e}; "
                   f"1/2 - D = {0.5 - D:.12f} vs (beta + sin b cos b)/pi = {(beta + np.sin(beta) * np.cos(beta)) / np.pi:.12f}; "
                   f"mu_2 = {np.cos(a) - np.sin(2 * a) / (2 * np.sin(a)):.1e}")


# ----------------------------------------------------------------------------------------------- Part D
def clip_area(P, n, t):
    """area of the polygon P (ccw, (m,2)) intersected with {<x,n> >= t} (Sutherland-Hodgman, one half-plane)."""
    Q = []
    m = len(P)
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        fa, fb = a @ n - t, b @ n - t
        if fa >= 0:
            Q.append(a)
        if (fa >= 0) != (fb >= 0):
            Q.append(a + (b - a) * (fa / (fa - fb)))
    if len(Q) < 3:
        return 0.0
    Q = np.array(Q)
    return 0.5 * np.sum(Q[:, 0] * np.roll(Q[:, 1], -1) - Q[:, 1] * np.roll(Q[:, 0], -1))


def chord_mid(P, n, t):
    pts = []
    m = len(P)
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        fa, fb = a @ n - t, b @ n - t
        if (fa >= 0) != (fb >= 0):
            pts.append(a + (b - a) * (fa / (fa - fb)))
    return 0.5 * (pts[0] + pts[1])


def floating_check(P, D, nth=720):
    area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - P[:, 1] * np.roll(P[:, 0], -1))
    delta = D * area
    ths = np.linspace(0, TWO_PI, nth, endpoint=False)
    T = np.empty(nth)
    for i, th in enumerate(ths):
        n = e(th)
        proj = P @ n
        T[i] = brentq(lambda t: clip_area(P, n, t) - delta, proj.min() + 1e-14, proj.max() - 1e-14, xtol=1e-15)
    worst = -np.inf
    for i, th in enumerate(ths):
        m = chord_mid(P, e(th), T[i])
        worst = max(worst, np.max(np.array([m @ e(ph) for ph in ths]) - T))
    return worst


def part_D(out):
    out.append("")
    out.append("=== Part D: Proposition 2.3 on polygons: max over theta, phi of <m(theta), e(phi)> - t_delta(phi) ===")
    rng = np.random.default_rng(7)
    ang = np.sort(rng.uniform(0, np.pi, 5))
    rad = rng.uniform(0.6, 1.4, 5)
    V = np.array([r * e(a) for a, r in zip(ang, rad)])
    V = np.vstack([V, -V])
    order = np.argsort(np.arctan2(V[:, 1], V[:, 0]))
    sym = V[order]
    # convex hull to be safe
    from scipy.spatial import ConvexHull
    sym = sym[ConvexHull(sym).vertices]
    tri = np.array([[1.0, 0.0], [-0.5, 0.9], [-0.4, -0.8]])
    for D in (0.05, 0.25, 0.45):
        out.append(f"D={D}: symmetric {len(sym)}-gon: {floating_check(sym, D):+.2e}   "
                   f"triangle (control): {floating_check(tri, D):+.2e}")


if __name__ == "__main__":
    out = []
    part_A(out)
    part_B(out)
    part_C(out)
    part_D(out)
    print("\n".join(out))
