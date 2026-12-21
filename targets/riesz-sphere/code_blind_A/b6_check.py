"""Direct numerical check of the B6 construction on S^2 in R^3 (m = 2, d = 3).

mu^eps = sigma + b * kappa_eps, where kappa_eps is the log-truncated planar profile of the verified paper,
placed on the tangent plane at the north pole x0 = e_3, scaled by r0 = eps*exp(-1/eps), and inverted onto
the unit sphere by iota(x) = p + 4(x-p)/|x-p|^2, p = -e_3 (density written in the polar angle theta below).
Everything is axisymmetric; the azimuthal integrals are evaluated in closed form (Gauss hypergeometric
functions), the polar integral by graded Gauss-Legendre panels with a singular substitution at the target.
This computation does not use the inversion identities (U), (star), (T): fields are computed directly.

Prints, for each eps: Lambda = max over S of |R^s mu^eps| (support = S), |R^s mu^eps(x_eps)| at the exterior
point x_eps = (2+r0)/(2-r0) e_3, and their ratio, to be compared with the limit (1 + rho_2(s)^2)^{1/2}.
"""
import os
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import hyp2f1, gamma

XG, WG = leggauss(int(os.environ.get("NGL", "12")))
XG = 0.5 * (XG + 1.0)
WG = 0.5 * WG


def rho2(s):
    return np.sqrt(np.pi) / 2 * gamma(1 - s / 2) / gamma((3 - s) / 2)


def N0_2(s):
    return np.pi ** 1.5 * gamma(s / 2) / gamma((s + 1) / 2)


def F21(A, B, C, z, w):
    """2F1(A,B;C;z) with w = 1 - z supplied accurately (C-A-B not an integer)."""
    z = np.asarray(z, float)
    w = np.asarray(w, float)
    out = np.empty_like(z)
    lo = z < 0.5
    out[lo] = hyp2f1(A, B, C, z[lo])
    ww = w[~lo]
    g = C - A - B
    t1 = gamma(C) * gamma(g) / (gamma(C - A) * gamma(C - B)) * hyp2f1(A, B, A + B - C + 1, ww)
    t2 = ww ** g * gamma(C) * gamma(-g) / (gamma(A) * gamma(B)) * hyp2f1(C - A, C - B, g + 1, ww)
    out[~lo] = t1 + t2
    return out


def ring(a, c, q):
    """G = int_0^{2pi} (a + c sin^2(phi/2))^{-q} dphi,  H = int_0^{2pi} sin^2(phi/2) (...)^{-q} dphi."""
    z = c / (a + c)
    w = a / (a + c)
    G = 2 * np.pi * a ** (-q) * np.sqrt(w) * F21(1 - q, 0.5, 1.0, z, w)
    H = np.pi * a ** (-q) * w ** 1.5 * F21(2 - q, 1.5, 2.0, z, w)
    return G, H


def selftest(s):
    rng = np.random.default_rng(1)
    q = (s + 1) / 2
    a = 10 ** rng.uniform(-8, 1, 20)
    c = 10 ** rng.uniform(-3, 1, 20)
    G, H = ring(a, c, q)
    Gu, _ = ring(a, c, (s - 1) / 2)
    errs = []
    for i in range(20):
        # brute force with a graded rule in phi near phi = 0 and 2pi
        nodes, wts = [], []
        edges = np.concatenate([[0.0], np.pi * 2.0 ** -np.arange(40, -1, -1)])
        for lo_, hi_ in zip(edges[:-1], edges[1:]):
            nodes.append(lo_ + (hi_ - lo_) * XG)
            wts.append((hi_ - lo_) * WG)
        ph = np.concatenate(nodes)
        wp = np.concatenate(wts)
        sn2 = np.sin(ph / 2) ** 2
        base = a[i] + c[i] * sn2
        g_bf = 2 * np.sum(wp * base ** (-q))
        h_bf = 2 * np.sum(wp * sn2 * base ** (-q))
        u_bf = 2 * np.sum(wp * base ** (-(s - 1) / 2))
        errs.append(max(abs(g_bf / G[i] - 1), abs(h_bf / H[i] - 1), abs(u_bf / Gu[i] - 1)))
    return max(errs)


class Profile:
    def __init__(self, s, eps):
        self.s, self.eps = s, eps
        self.r0 = eps * np.exp(-1 / eps)

    def kappa(self, th):
        s, eps, r0 = self.s, self.eps, self.r0
        rho = 2 * np.tan(th / 2) / r0
        with np.errstate(divide="ignore", invalid="ignore"):
            g = np.clip(1 - np.abs(eps * np.log(rho)), 0, None)
            f = np.where(g > 0, rho ** (s - 2) * g, 0.0)
        ch = np.cos(th / 2)
        return np.where(g > 0, r0 ** (s - 2) * f * (2 / ch) ** (1 - s) * ch ** -4, 0.0)

    def kinks(self):
        r0, eps = self.r0, self.eps
        return [2 * np.arctan(r0 * t / 2) for t in (np.exp(-1 / eps), 1.0, np.exp(1 / eps))]


def theta_rule(alpha, s, extra, th_min):
    pts = set([0.0, np.pi] + [t for t in extra if 0 < t < np.pi])
    t = np.pi
    while t > th_min:
        t /= 2
        pts.add(t)
    if alpha is not None:
        pts.add(alpha)
        for side in (+1, -1):
            D = (np.pi - alpha) if side > 0 else alpha
            if D <= 0:
                continue
            dmin = 1e-5 * max(min(alpha, np.pi - alpha), th_min) if 0 < alpha < np.pi else 1e-5 * th_min
            d = D
            while d > dmin:
                d /= 2
                pts.add(alpha + side * d)
    B = np.array(sorted(pts))
    k = 2 / (2 - s)
    al = 0.0 if alpha is None else alpha
    nodes, offs, wts = [], [], []
    for lo, hi in zip(B[:-1], B[1:]):
        if alpha is not None and lo == alpha:
            dl = (hi - lo) * XG ** k
            nodes.append(lo + dl)
            offs.append(dl)
            wts.append((hi - lo) * k * XG ** (k - 1) * WG)
        elif alpha is not None and hi == alpha:
            dl = -(hi - lo) * XG ** k
            nodes.append(hi + dl)
            offs.append(dl)
            wts.append((hi - lo) * k * XG ** (k - 1) * WG)
        else:
            t = lo + (hi - lo) * XG
            nodes.append(t)
            offs.append(t - al)
            wts.append((hi - lo) * WG)
    # offs = theta - alpha, computed without cancellation next to the target
    return np.concatenate(nodes), np.concatenate(offs), np.concatenate(wts)


def field(dens, s, alpha, delta, extra, th_min):
    """R^s(dens * sigma) at X = (1 + delta)(sin alpha, 0, cos alpha); returns (Rx, Rz, U).

    delta = |X| - 1 is passed explicitly, and all differences are written as products of sines of
    half-angles of theta - alpha, so that nothing cancels when theta is within 1e-30 of alpha."""
    th, dth, w = theta_rule(alpha if delta == 0 else None, s, extra, th_min)
    if delta != 0:
        dth = th - alpha
    f = dens(th)
    rX = 1 + delta
    sh = np.sin(dth / 2)
    a = delta ** 2 + 4 * rX * sh ** 2
    c = 4 * rX * np.sin(th) * np.sin(alpha)
    q = (s + 1) / 2
    G, H = ring(a, c, q)
    Gu, _ = ring(a, c, (s - 1) / 2)
    st = np.sin(th)
    mid = alpha + dth / 2
    num_x = 2 * np.cos(mid) * sh - delta * np.sin(alpha)  # sin(th) - rX sin(alpha)
    num_z = -2 * np.sin(mid) * sh - delta * np.cos(alpha)  # cos(th) - rX cos(alpha)
    Rx = np.sum(w * f * st * (num_x * G - 2 * st * H))
    Rz = np.sum(w * f * st * num_z * G)
    U = np.sum(w * f * st * Gu)
    return Rx, Rz, U


def run(s, eps_list):
    rho = rho2(s)
    N0 = N0_2(s)
    A = np.pi * 2 ** (3 - s) / (3 - s)
    b = rho ** 2 * A * 2 ** (s - 1) / N0
    print(f"s={s}: rho_2(s)={rho:.6f}  limit (1+rho^2)^(1/2)={np.sqrt(1 + rho ** 2):.6f}  A={A:.6f}  b={b:.6f}"
          f"  ring-kernel selftest err={selftest(s):.1e}", flush=True)
    # uniform sphere check: R^s sigma(y) = -A y on S
    one = lambda t: np.ones_like(t)
    errs = []
    for al in (0.0, 0.3, 1.0, 2.5):
        Rx, Rz, U = field(one, s, al, 0.0, [], 1e-6)
        errs.append(np.hypot(Rx + A * np.sin(al), Rz + A * np.cos(al)) / A)
    print(f"  uniform sphere: max |R + A y|/A = {max(errs):.1e}", flush=True)
    for eps in eps_list:
        P = Profile(s, eps)
        dens = lambda t: 1.0 + b * P.kappa(t)
        kinks = P.kinks()
        th_min = 0.25 * kinks[0]
        ndec = np.log10(0.6 / (0.1 * kinks[0]))
        alphas = np.unique(np.concatenate([[0.0], np.geomspace(0.1 * kinks[0], 0.6, max(360, int(30 * ndec))),
                                           np.linspace(0.6, np.pi, 60)]))
        best, best_al, nerr = 0.0, None, 0.0

        def probe(al):
            nonlocal best, best_al, nerr
            Rx, Rz, U = field(dens, s, al, 0.0, kinks, th_min)
            nr = np.hypot(Rx, Rz)
            if not np.isfinite(nr):
                raise RuntimeError(f"non-finite field at theta={al}")
            nerr = max(nerr, abs(Rx * np.sin(al) + Rz * np.cos(al) + U / 2) / U)
            if nr > best:
                best, best_al = nr, al

        for al in alphas:
            probe(al)
        coarse = best
        for _ in range(2):  # local refinement around the sampled maximum
            c0 = best_al
            for al in (np.geomspace(c0 / 1.15, min(c0 * 1.15, np.pi), 41) if c0 > 0 else []):
                probe(al)
        refine_gain = best / coarse - 1
        delta = 2 * P.r0 / (2 - P.r0)  # x_eps = (1 + delta) e_3 = (2 + r0)/(2 - r0) e_3
        Rx, Rz, _ = field(dens, s, 0.0, delta, kinks, th_min)
        ext = np.hypot(Rx, Rz)
        print(f"  eps={eps:.3f} r0={P.r0:.3e}: Lambda/A={best / A:.5f} (at theta={best_al:.3e}; "
              f"(1+rho^2)^(1/2)={np.sqrt(1 + rho ** 2):.5f})  |R(x_eps)|/A={ext / A:.5f} (1+rho^2={1 + rho ** 2:.5f})"
              f"  ratio={ext / best:.5f}  normal-comp err on S={nerr:.1e}  refinement gain={refine_gain:.1e}", flush=True)


if __name__ == "__main__":
    s = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5
    eps_list = [float(e) for e in sys.argv[2:]] or [0.5, 0.35, 0.25]
    run(s, eps_list)
