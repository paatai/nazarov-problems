"""Curated by Paata Ivanisvili

Sanity checks for blind_reconstruction_A2.md (floating point; no proof depends on them).

A  Theorem 4, explicit constants at given n: normalization of the exact radial laws, gain of one step of M on the cone D,
   mass of D under one sphere average, final inequality.
B  Theorem 4, size of the effect: critical gain c*(n) = n-2-alpha(K) for the cylinder, by value iteration for homogeneous functions
   |y|^{-(n-2)+c} Psi(sqrt(n) t/|y|); compared with the needed 2/(n-1).  "inf" is the limit problem n -> infinity.
C  Theorem 3(c): averages A_r h(x) - h(x) in R^3 for cube and cross-polytope.
D  the exact laws used in A against direct quadrature in low dimension.
E  as B for small n, on a wide grid and with radii q >= 1 included.

Usage: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 checks2.py [A B C D E]
"""
import sys
import numpy as np
from scipy.special import betainc, betaln, gammaln


# ---------- exact laws ----------
def law_ball(q, m, zeta):
    """density in zeta of |z| under |z|^{-(m-2)} dz / norm. on the ball B(y,q) in R^m, |y| = 1 (q < 1).

    Equals zeta |S^{m-2}| J(chi) / (omega_m q^m), J(chi) = int_0^chi sin^{m-2}, cos chi = (1+zeta^2-q^2)/(2 zeta) > 0, and
    J(chi) = sin^{m-1}(chi) cos(chi)/(m-1) 2F1(m/2, 1; (m+1)/2; sin^2 chi);
    (sin chi / q)^2 = 1 - (zeta - (1-q^2)/zeta)^2 / (4 q^2)."""
    zeta = np.asarray(zeta, float)
    cosx = (1 + zeta ** 2 - q * q) / (2 * zeta)
    r2 = 1 - (zeta - (1 - q * q) / zeta) ** 2 / (4 * q * q)
    ok = (cosx < 1) & (r2 > 0)
    lograt = gammaln(m / 2 + 1) - gammaln((m + 1) / 2) - 0.5 * np.log(np.pi)  # omega_{m-1}/omega_m
    out = np.zeros_like(zeta)
    x = 1 - cosx[ok] ** 2
    F = np.zeros_like(x)
    far = x < 0.95
    if far.any():  # power series, ratio < 0.95
        term = np.ones(far.sum())
        for k in range(700):
            F[far] += term
            term = term * x[far] * (m / 2 + k) / ((m + 1) / 2 + k)
    near = ~far
    if near.any():  # incomplete beta function; no underflow because sin chi is close to 1
        xn = x[near]
        J = 0.5 * np.exp(betaln(0.5, (m - 1) / 2)) * betainc((m - 1) / 2, 0.5, xn)
        J = np.where(J > 0, J, 1e-300)
        lF = np.log((m - 1) * J) - (m - 1) / 2 * np.log(xn) - 0.5 * np.log(1 - xn)
        F[near] = np.exp(np.minimum(lF, 600.0)) * (J > 1e-299)
    out[ok] = zeta[ok] * cosx[ok] * F * np.exp(lograt + (m - 1) / 2 * np.log(r2[ok])) / q
    return out


def upper_int(w, n):
    """int_0^w (1+s^2)^{-(n-2)/2} ds."""
    w = np.asarray(w, float)
    a = (n - 3) / 2
    full = 0.5 * np.exp(betaln(0.5, a))
    return np.sign(w) * full * betainc(0.5, a, w * w / (1 + w * w))


def test_A(ns=(20000, 50000, 400000)):
    print("A: explicit constants of Theorem 4")
    q = np.sqrt(0.9975)
    for n in ns:
        m = n - 1
        zs = np.sqrt(1 - q * q)
        zeta = np.linspace(max(1 - q, zs - 40 / np.sqrt(n)) + 1e-12, zs + 40 / np.sqrt(n), 40001)
        zeta = zeta[zeta < 1 + q]
        dens = law_ball(q, m, zeta)
        mass = np.trapezoid(dens, zeta)
        tail = np.trapezoid(np.where(zeta > 0.1, dens, 0), zeta)
        tau = q * np.sqrt(3 / (n + 1))
        out = []
        for th in (0.6, 0.65, 0.7, 0.75, 0.8):
            t = th * tau
            inner = (upper_int((t + tau) / zeta, n) - upper_int((t - tau) / zeta, n)) / (2 * tau)
            inner = np.where(zeta >= 0.01, inner, 0)  # only |z| >= 1 when |y| >= 100
            out.append(np.trapezoid(dens * inner, zeta) * (1 + t * t) ** ((n - 2) / 2))
        # sphere average from |x| = R_0 = 2n, rho^2 = R_0^2 (1 - 1.21/n)
        s = 1.1 / np.sqrt(n)
        rho = np.sqrt(1 - s * s)
        lam = np.linspace(-8, 8, 32001)
        logc = gammaln(n / 2) - gammaln((n - 1) / 2) - 0.5 * np.log(np.pi)
        base = 1 - (s * np.sinh(lam) / rho) ** 2
        dl = np.where(base > 0, np.exp(logc - np.log(rho) + (n - 3) / 2 * np.log(np.where(base > 0, base, 1)) + np.log(s) + lam), 0)
        tot = np.trapezoid(dl, lam)
        L = (lam >= 0) & (lam <= 0.5)
        pl = np.trapezoid(dl[L], lam[L])
        # law of the first coordinate on S^{n-2}
        W = np.linspace(-9, 9, 72001)
        b = 1 - W * W / n
        lw = gammaln((n - 1) / 2) - gammaln((n - 2) / 2) - 0.5 * np.log(np.pi) - 0.5 * np.log(n)
        fw = np.exp(lw + (n - 4) / 2 * np.log(b))
        cdf = np.concatenate([[0], np.cumsum(0.5 * (fw[1:] + fw[:-1]) * np.diff(W))])
        best = []
        for c in np.concatenate([np.linspace(0, 0.99, 100), 1 - np.geomspace(1e-2, 1e-9, 40)]):
            T = s * np.sqrt(n) * np.cosh(lam)
            S = np.sqrt(np.maximum(1 - (s * np.cosh(lam)) ** 2, 1e-300)) * np.sqrt(1 - c * c)
            P = np.interp((1.38 - c * T) / S, W, cdf) - np.interp((1.04 - c * T) / S, W, cdf)
            P = P + np.interp((-1.04 - c * T) / S, W, cdf) - np.interp((-1.38 - c * T) / S, W, cdf)
            best.append((np.trapezoid((dl * P)[L], lam[L]), np.trapezoid(dl * P, lam), c))
        mn = min(best)
        need = (2 * n) ** (2 / (n - 1)) - 1
        print("  n=%d: mass(ball law)=%.6f, P(|z|>0.1|y|)=%.2e, gains on D (theta=.6...8): %s" % (n, mass, tail, " ".join("%.4f" % v for v in out)))
        print("     mass(sphere law)=%.6f, P(0<=lam<=.5)=%.4f (used .24), min_c Pi(D, lam in [0,.5])=%.4f at c=%.3f (used .0124), all lam: %.4f" % (tot, pl, mn[0], mn[2], min(b2[1] for b2 in best)))
        print("     needed relative gain (2n)^{2/(n-1)}-1 = %.5f, proved .00248, with the numbers of this run %.4f" % (need, (min(out) - 1) * mn[0]))


# ---------- value iteration ----------
def make_steps(n, qs):
    steps = []
    for q in qs:
        if n is None:
            z = np.array([np.sqrt(1 - q * q)])
            w = np.array([1.0])
        else:
            m = n - 1
            zc = np.sqrt(1 - q * q)
            wid = 9 / np.sqrt(n)
            lo, hi = max(1 - q, zc - wid * max(1, 1)), min(1 + q, zc + wid)
            e = np.linspace(lo, hi, 81)
            z = 0.5 * (e[1:] + e[:-1])
            w = law_ball(q, m, z) * np.diff(e)
            w = w / w.sum()
        steps.append((q, z, w))
    return steps


def cstar(n, qs, smax=6.0, ds=0.05, iters=240, nbis=8):
    """bisection in c: the iteration Psi -> max_q A_q Psi stays bounded iff c >= c*."""
    edges = np.arange(-smax, smax + ds / 2, ds)
    s = 0.5 * (edges[1:] + edges[:-1])
    steps = make_steps(n, qs)
    a = np.sqrt(3.0) if n is None else np.sqrt(3.0 * n / (n + 1))
    psi0 = np.exp(-s * s / 2) if n is None else (1 + s * s / n) ** (-(n - 2) / 2)
    pre = []
    for q, z, w in steps:
        up = (s[:, None] + a * q) / z[None, :]
        dn = (s[:, None] - a * q) / z[None, :]
        pre.append((up, dn, z, w, 1 / (2 * a * q)))

    def growth(c):
        psi = psi0.copy()
        hist = []
        for k in range(iters):
            C = np.concatenate([[0], np.cumsum(psi * np.diff(edges))])
            new = psi.copy()
            for up, dn, z, w, f in pre:
                val = (np.interp(up, edges, C) - np.interp(dn, edges, C)) @ (w * z ** c) * f
                np.maximum(new, val, out=new)
            hist.append(np.log(np.max(new / psi0)))
            psi = new
        return (hist[-1] - hist[-1 - iters // 4]) / (iters // 4), hist[-1]

    lo, hi = 0.0, 1.0
    for _ in range(nbis):
        mid = 0.5 * (lo + hi)
        g, last = growth(mid)
        if g > 3e-4:
            lo = mid
        else:
            hi = mid
    return lo, hi


def test_B(ns=(None, 20000, 1000, 100, 50, 30, 20, 15, 12, 10, 8, 6)):
    print("B: gain c*(n) = n-2-alpha(B^{n-1} x [-1,1]) (lower estimate, steps q in [0.15,0.9995]) and needed 2/(n-1)")
    qs = np.concatenate([np.linspace(0.15, 0.95, 17), 1 - np.geomspace(0.04, 5e-4, 8)])
    for n in ns:
        lo, hi = cstar(n, qs)
        print("  n=%s: c* in [%.3f, %.3f], needed %.4f" % ("inf" if n is None else n, lo, hi, 0 if n is None else 2 / (n - 1)), flush=True)


def test_C():
    print("C: Theorem 3(c), n = 3")
    # exact averages of 1/|x| over boxes by Gauss-Legendre
    g, w = np.polynomial.legendre.leggauss(40)
    def cube_avg(x, r):
        a = [x[i] + r * g for i in range(3)]
        X, Y, Z = np.meshgrid(*a, indexing="ij")
        W = w[:, None, None] * w[None, :, None] * w[None, None, :] / 8
        return np.sum(W / np.sqrt(X * X + Y * Y + Z * Z))
    d = np.ones(3) / np.sqrt(3)
    e = np.array([1.0, 0, 0])
    for r in (0.1, 0.2, 0.3):
        print("  cube, r=%.1f: A_r h - h at (1,1,1)/sqrt3: %+.3e, at e_1: %+.3e" % (r, cube_avg(d, r) - 1, cube_avg(e, r) - 1))
    # cross-polytope: Dirichlet sampling through a product rule on the simplex in each octant
    def cross_avg(x, r):
        u = 0.5 * (g + 1)
        U, V, T = np.meshgrid(u, u, u, indexing="ij")
        W = (w / 2)[:, None, None] * (w / 2)[None, :, None] * (w / 2)[None, None, :]
        p = [U, (1 - U) * V, (1 - U) * (1 - V) * T]
        W = W * (1 - U) ** 2 * (1 - V) * 6
        tot = 0
        for s1 in (1, -1):
            for s2 in (1, -1):
                for s3 in (1, -1):
                    X = x[0] + r * s1 * p[0]
                    Y = x[1] + r * s2 * p[1]
                    Z = x[2] + r * s3 * p[2]
                    tot += np.sum(W / np.sqrt(X * X + Y * Y + Z * Z)) / 8
        return tot
    for r in (0.1, 0.2, 0.3):
        print("  cross-polytope, r=%.1f: at (1,1,1)/sqrt3: %+.3e, at e_1: %+.3e" % (r, cross_avg(d, r) - 1, cross_avg(e, r) - 1))


def law_general(q, m, zeta):
    """as law_ball, for all q > 0 and small m (mass < 1 if q > 1)."""
    cosx = np.clip((1 + zeta ** 2 - q * q) / (2 * zeta), -1, 1)
    full = np.exp(betaln(0.5, (m - 1) / 2))
    half = 0.5 * full * betainc((m - 1) / 2, 0.5, 1 - cosx ** 2)
    J = np.where(cosx >= 0, half, full - half)
    ratio = np.exp(gammaln(m / 2 + 1) - gammaln((m + 1) / 2)) / np.sqrt(np.pi)
    return zeta * (m - 1) * ratio * J / q ** m


def test_E(ns=(10, 11, 12, 13, 14, 16)):
    """refined value iteration for small n: wide nonuniform grid, radii q in [0.12, 2.5] (q >= 1 included)."""
    print("E: small n, wide grid, all radii: c*(n) and needed 2/(n-1)")
    qs = np.concatenate([np.linspace(0.12, 0.92, 15), 1 - np.geomspace(0.05, 1e-3, 6), [1.0, 1.03, 1.07, 1.15, 1.3, 1.6, 2.0, 2.5]])
    for n in ns:
        m = n - 1
        un = np.linspace(-1, 1, 221)
        edges = 60 * np.sinh(5.0 * un) / np.sinh(5.0)
        s = 0.5 * (edges[1:] + edges[:-1])
        a = np.sqrt(3.0 * n / (n + 1))
        psi0 = (1 + s * s / n) ** (-(n - 2) / 2)
        pre = []
        for q in qs:
            g, w = np.polynomial.legendre.leggauss(60)
            lo = abs(1 - q)
            mid, rad = (lo + 1 + q) / 2, (1 + q - lo) / 2
            ze = mid + rad * np.sin(np.pi / 2 * g)
            wz = w * rad * np.pi / 2 * np.cos(np.pi / 2 * g)
            if q > 1:  # full spheres |z| < q - 1
                g2, w2 = np.polynomial.legendre.leggauss(30)
                ze = np.concatenate([ze, (q - 1) * (g2 + 1) / 2])
                wz = np.concatenate([wz, w2 * (q - 1) / 2])
            W = wz * law_general(q, m, ze)
            pre.append(((s[:, None] + a * q) / ze[None, :], (s[:, None] - a * q) / ze[None, :], ze, W, 1 / (2 * a * q)))
        i0 = len(s) // 2

        def rate(c, iters=260):
            psi = psi0.copy()
            h = []
            for _ in range(iters):
                C = np.concatenate([[0], np.cumsum(psi * np.diff(edges))])
                new = psi.copy()
                for up, dn, ze, W, f in pre:
                    np.maximum(new, (np.interp(up, edges, C) - np.interp(dn, edges, C)) @ (W * ze ** c) * f, out=new)
                h.append(np.log(new[i0]))
                psi = new
            return (h[-1] - h[-61]) / 60

        lo, hi = 0.08, 0.32
        for _ in range(7):
            mid = 0.5 * (lo + hi)
            if rate(mid) > 3e-4:
                lo = mid
            else:
                hi = mid
        chk = np.sum(pre[7][3])
        print("  n=%d: c* in [%.4f, %.4f], needed %.4f   (mass check %.6f)" % (n, lo, hi, 2 / (n - 1), chk), flush=True)


def test_D():
    print("D: exact laws of Section 8 against direct quadrature in low dimension")
    g, w = np.polynomial.legendre.leggauss(400)
    for n, q, th in ((6, 0.9, 0.7), (6, 0.5, 0.2), (9, 0.95, 0.6)):
        m = n - 1
        tau = q * np.sqrt(3 / (n + 1))
        t = th * tau
        # direct: z = y + u(-cos f, sin f), density m u^{m-1}/q^m du * sin^{m-2} f df / norm; sigma uniform
        u = q * (g + 1) / 2
        wu = w / 2 * q * m * u ** (m - 1) / q ** m
        f = np.pi * (g + 1) / 2
        wf = w * np.sin(f) ** (m - 2)
        wf = wf / wf.sum()
        U, F = np.meshgrid(u, f, indexing="ij")
        z2 = 1 + U ** 2 - 2 * U * np.cos(F)
        gs, ws = np.polynomial.legendre.leggauss(60)
        val = 0
        for a, b in zip(gs, ws):
            val += b / 2 * np.sum(wu[:, None] * wf[None, :] * (z2 + (t + tau * a) ** 2) ** (-(n - 2) / 2))
        # formula with the law of zeta
        ze = 1 + q * np.sin(np.pi / 2 * g)
        wz = w * q * np.pi / 2 * np.cos(np.pi / 2 * g)
        inner = (upper_int((t + tau) / ze, n) - upper_int((t - tau) / ze, n)) / (2 * tau)
        val2 = np.sum(wz * law_ball(q, m, ze) * inner)
        print("  one step: n=%d q=%.2f: direct %.8f, formula %.8f, h(x) %.8f" % (n, q, val, val2, (1 + t * t) ** (-(n - 2) / 2)))
    for n, s in ((6, 0.3), (9, 0.5)):
        rho = np.sqrt(1 - s * s)
        f = np.pi * (g + 1) / 2
        wf = w * np.sin(f) ** (n - 2)
        wf = wf / wf.sum()
        ze = np.sqrt(1 + rho ** 2 - 2 * rho * np.cos(f))
        d0, d1 = np.sum(wf * ze ** (2.0 - n)), np.sum(wf * ze ** (3.0 - n))
        lmax = np.log((1 + rho) / s)
        lam = lmax * np.sin(np.pi / 2 * g)
        wl = w * lmax * np.pi / 2 * np.cos(np.pi / 2 * g)
        cn = np.exp(gammaln(n / 2) - gammaln((n - 1) / 2)) / np.sqrt(np.pi)
        dens = cn * s / rho * np.maximum(1 - (s * np.sinh(lam) / rho) ** 2, 0) ** ((n - 3) / 2) * np.exp(lam)
        print("  sphere: n=%d s=%.1f: mass %.8f / %.8f, mean of zeta %.8f / %.8f" % (n, s, d0, np.sum(wl * dens), d1, np.sum(wl * dens * s * np.exp(lam))))


if __name__ == "__main__":
    for k in (sys.argv[1:] or ["A", "B", "C", "D", "E"]):
        globals()["test_" + k]()
