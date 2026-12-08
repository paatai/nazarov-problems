"""Blind reconstructor numerics (evidence only) for flotation-homothety G1-G5.

Bodies are origin-symmetric C^2_+ bodies given by a trigonometric support function
h(b) = c0 + sum_{k even} (a_k cos kb + s_k sin kb); boundary x(b) = h e(b) + h' e'(b).
"""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

rng = np.random.default_rng(12345)


def e(t):
    return np.array([np.cos(t), np.sin(t)])


def ep(t):
    return np.array([-np.sin(t), np.cos(t)])


class Body:
    def __init__(self, ks, a, s, c0=1.0):
        self.ks = np.asarray(ks, float)
        self.a = np.asarray(a, float)
        self.s = np.asarray(s, float)
        self.c0 = c0
        bb = np.linspace(0, 2 * np.pi, 4001)
        r = self.r(bb)
        assert r.min() > 0, "not C^2_+"
        self.area = quad(lambda b: 0.5 * self.h(b) * self.r(b), 0, 2 * np.pi, limit=400, epsabs=1e-14, epsrel=1e-14)[0]
        self.hmin, self.hmax = self.h(bb).min(), self.h(bb).max()
        self.rmin, self.rmax = r.min(), r.max()

    def h(self, b):
        b = np.asarray(b, float)
        return self.c0 + np.sum(self.a[:, None] * np.cos(np.outer(self.ks, b)) + self.s[:, None] * np.sin(np.outer(self.ks, b)), axis=0) if b.ndim else \
            self.c0 + np.sum(self.a * np.cos(self.ks * b) + self.s * np.sin(self.ks * b))

    def hp(self, b):
        return np.sum(-self.ks * self.a * np.sin(self.ks * b) + self.ks * self.s * np.cos(self.ks * b))

    def hpp(self, b):
        b = np.asarray(b, float)
        if b.ndim:
            return np.sum(-(self.ks ** 2)[:, None] * (self.a[:, None] * np.cos(np.outer(self.ks, b)) + self.s[:, None] * np.sin(np.outer(self.ks, b))), axis=0)
        return np.sum(-(self.ks ** 2) * (self.a * np.cos(self.ks * b) + self.s * np.sin(self.ks * b)))

    def r(self, b):
        return self.h(b) + self.hpp(b)

    def x(self, b):
        return self.h(b) * e(b) + self.hp(b) * ep(b)

    # chord {<x,e(th)> = u}: right endpoint has normal in (th, th+pi), left in (th-pi, th)
    def beta_plus(self, th, u):
        return brentq(lambda b: self.x(b) @ e(th) - u, th, th + np.pi, xtol=1e-15, rtol=1e-15)

    def beta_minus(self, th, u):
        return brentq(lambda b: self.x(b) @ e(th) - u, th - np.pi, th, xtol=1e-15, rtol=1e-15)

    def chord(self, th, u):
        bp, bm = self.beta_plus(th, u), self.beta_minus(th, u)
        return bp, bm, self.x(bp), self.x(bm)

    def ell(self, th, u):
        _, _, P, M = self.chord(th, u)
        return (P - M) @ ep(th)

    def cap_area(self, th, t):
        bp, bm, P, M = self.chord(th, t)
        arc = quad(lambda b: 0.5 * self.h(b) * self.r(b), bm, bp, limit=400, epsabs=1e-14, epsrel=1e-14)[0]
        return arc + 0.5 * (P[0] * M[1] - P[1] * M[0])

    def psi(self, th):
        return self.beta_plus(th, 0.0)

    def F(self, th):  # Phi_0 = h(th) rho(th+pi/2)
        return self.h(th) * (self.x(self.psi(th)) @ ep(th))

    def Phi_lam(self, th, lam):
        return (self.area / 2 - self.cap_area(th, lam * self.h(th))) / (2 * lam)

    def Psi2(self, th):
        ps = self.psi(th)
        a = np.sin(ps - th)
        return -self.h(th) ** 3 / (self.r(ps) * 6 * a ** 3)

    def support_violation(self, p, n=20000):
        bb = np.linspace(0, 2 * np.pi, n, endpoint=False)
        return np.max(p[0] * np.cos(bb) + p[1] * np.sin(bb) - self.h(bb))


def random_body(scale=0.25, kmax=8):
    while True:
        ks = np.arange(2, kmax + 1, 2)
        a = rng.normal(size=len(ks)) * scale / ks ** 2
        s = rng.normal(size=len(ks)) * scale / ks ** 2
        try:
            return Body(ks, a, s)
        except AssertionError:
            continue


def test_midpoint(B, ntests=6):
    out = []
    for _ in range(ntests):
        th = rng.uniform(0, 2 * np.pi)
        t = rng.uniform(0.05, 0.95) * B.h(th)
        bp, bm, P, M = B.chord(th, t)
        m = 0.5 * (P + M)
        # reflected cap 2m - Q inside K: test boundary arc points of Q (extreme points of Q)
        worst = -np.inf
        for b in np.linspace(bm, bp, 400):
            worst = max(worst, B.support_violation(2 * m - B.x(b), n=4000))
        delta = B.cap_area(th, t)
        # min cap area over lines through m
        phis = np.linspace(0, 2 * np.pi, 721)
        caps = [B.cap_area(ph, m @ e(ph)) for ph in phis]
        out.append((th, t / B.h(th), worst, delta, min(caps), phis[int(np.argmin(caps))] % (2 * np.pi), th % (2 * np.pi)))
    return out


def test_G2a(B, lams=(0.3, 0.1, 0.03)):
    ths = np.linspace(0, np.pi, 41)
    res = []
    for lam in lams:
        ratio = max((B.F(th) - B.Phi_lam(th, lam)) / (lam * B.F(th)) for th in ths)
        mn = min((B.F(th) - B.Phi_lam(th, lam)) for th in ths)
        res.append((lam, ratio, mn))
    return res


def test_G3(B, lams=(0.08, 0.04, 0.02, 0.01)):
    ths = np.linspace(0, np.pi, 13)
    res = []
    for lam in lams:
        err = max(abs((B.Phi_lam(th, lam) - B.F(th)) / lam ** 2 - B.Psi2(th)) for th in ths)
        res.append((lam, err))
    # derivative check: d/dth (Phi_lam - Phi_0) / lam^2 bounded
    dres = []
    for lam in lams:
        hstep = 1e-4
        d = max(abs(((B.Phi_lam(th + hstep, lam) - B.F(th + hstep)) - (B.Phi_lam(th - hstep, lam) - B.F(th - hstep))) / (2 * hstep)) / lam ** 2 for th in ths)
        dres.append((lam, d))
    return res, dres


def test_G5(B, n=181):
    ths = np.linspace(0, np.pi, n)
    worst_low, worst_ratio = np.inf, 0.0
    for th in ths:
        ps = B.psi(th)
        d = B.F(th) - B.F(ps)
        y = B.x(ps)
        Fp = (y @ y) / B.h(ps) * (B.x(th) @ e(ps))  # analytic F'
        hs = 1e-5
        Fp_fd = (B.F(th + hs) - B.F(th - hs)) / (2 * hs)
        assert abs(Fp - Fp_fd) < 1e-6 * max(1, abs(Fp)), (Fp, Fp_fd)
        worst_low = min(worst_low, d)
        if abs(Fp) > 1e-10:
            worst_ratio = max(worst_ratio, d / Fp ** 2)
    return worst_low, worst_ratio


if __name__ == "__main__":
    for trial in range(3):
        B = random_body(scale=0.6 if trial == 2 else 0.3)
        print(f"=== body {trial}: h in [{B.hmin:.3f},{B.hmax:.3f}], r in [{B.rmin:.3f},{B.rmax:.3f}], area {B.area:.5f}")
        for row in test_midpoint(B, ntests=4):
            print("  midpoint: th=%.3f t/h=%.2f max support violation of 2m-Q: %.2e ; delta=%.6f min cap through m=%.6f at phi=%.3f (th=%.3f)" % row)
        for lam, ratio, mn in test_G2a(B):
            print(f"  G2a: lam={lam}: max (F-Phi_lam)/(lam F) = {ratio:.4f} (claim <= 0.5), min(F-Phi_lam) = {mn:.2e} (claim >= 0)")
        res, dres = test_G3(B)
        for (lam, err), (_, d) in zip(res, dres):
            print(f"  G3: lam={lam}: max |(Phi_lam-Phi_0)/lam^2 - Psi2| = {err:.3e};  max |d/dth(Phi_lam-Phi_0)|/lam^2 = {d:.3f}")
        lo, ratio = test_G5(B)
        print(f"  G5: min_th F(th)-F(psi(th)) = {lo:.3e} (claim >= 0);  max (F-F o psi)/F'^2 = {ratio:.4f}")
