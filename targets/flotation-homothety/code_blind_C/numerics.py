"""Numerical sanity checks (double precision; EVIDENCE ONLY, no proof uses them).

Bodies h = 1 + v with v a trigonometric polynomial on the modes |k| >= 4 (so (N) holds).
 (1) first-variation formula of Lemma L (finite differences in t);
 (2) Prop C': ratio ||N||_{L2} / ((d2/lam^2) W) against the proved constant K;
 (3) Lemma I identity q (q o psi)(1 + e1) = F^4;  Lemma D: 0 <= F - F o psi <= C_* F'^2;
 (4) Prop A ingredients: sup|E'|, sup|E''|, osc E4 against B1, B2, osc-bound (computed with d = d4 of the body);
 (5) Lemma S: d2 <= C_S' ||q - kappa||  (kappa = midrange of q).
"""
import numpy as np
import sys
from numpy.polynomial.legendre import leggauss

sys.path.insert(0, ".")


class Body:
    def __init__(self, modes, t=1.0):
        self.modes = modes      # list of (k, a, b): v = sum a cos k th + b sin k th
        self.t = t

    def v(self, th, j=0):
        out = np.zeros_like(th, dtype=float)
        for k, a, b in self.modes:
            # j-th derivative of a cos + b sin
            c = [(a, b), (b * k, -a * k), (-a * k * k, -b * k * k), (-b * k**3, a * k**3), (a * k**4, b * k**4)][j]
            out += c[0] * np.cos(k * th) + c[1] * np.sin(k * th)
        return self.t * out

    def h(self, th, j=0):
        return (1.0 if j == 0 else 0.0) + self.v(th, j)

    def r(self, th, j=0):
        return self.v(th, j) + self.v(th, j + 2) + (1.0 if j == 0 else 0.0)

    def dnorm(self, J):
        th = np.linspace(0, np.pi, 4001)
        return sum(np.max(np.abs(self.v(th, j))) for j in range(J + 1))

    def beta(self, th, u):
        """chord endpoint beta_+(theta, u) by vectorised Newton from the disc solution."""
        th, u = np.broadcast_arrays(np.asarray(th, float), np.asarray(u, float))
        b = th + np.arccos(np.clip(u, -1, 1))
        for _ in range(30):
            G = self.h(b) * np.cos(b - th) - self.h(b, 1) * np.sin(b - th) - u
            Gp = -self.r(b) * np.sin(b - th)
            step = G / Gp
            b = b - step
            if np.max(np.abs(step)) < 1e-15:
                break
        return b

    def bfun(self, th, u):
        be = self.beta(th, u)
        return self.h(be) * np.sin(be - th) + self.h(be, 1) * np.cos(be - th)

    def ell(self, th, u):
        return self.bfun(th, u) + self.bfun(th, -u)

    def Phi(self, th, lam, n=64):
        x, w = leggauss(n)
        hh = self.h(th)
        s = 0.5 * (x[None, :] + 1) * hh[:, None]
        val = self.ell(np.repeat(th[:, None], n, 1), lam * s)
        return 0.5 * np.sum(w[None, :] * val, 1) * 0.5 * hh

    def F(self, th):
        return self.h(th) * self.bfun(th, 0 * th)

    def Xi(self, th, u):
        be = self.beta(th, u)
        return -1.0 / (self.r(be) * np.sin(be - th)**3)

    def Ecal(self, th, lam, n=64):
        x, w = leggauss(n)
        hh = self.h(th)
        s = 0.5 * (x[None, :] + 1) * hh[:, None]
        T = np.repeat(th[:, None], n, 1)
        G = self.Xi(T, lam * s) + self.Xi(T, -lam * s)
        return 0.25 * np.sum(w[None, :] * (hh[:, None] - s)**2 * G, 1) * 0.5 * hh

    def Psi2(self, th):
        ps = self.beta(th, 0 * th)
        return -self.h(th)**3 / (6 * self.r(ps) * np.sin(ps - th)**3)


def spec_deriv(f, period, j):
    n = len(f)
    k = np.fft.fftfreq(n, d=period / n) * 2 * np.pi
    return np.real(np.fft.ifft((1j * k)**j * np.fft.fft(f)))


def mult(k, lam):
    b = np.arcsin(lam)
    return np.cos(b) + (-1.0)**(k // 2) * np.sin(k * b) / (k * np.sin(b))


rng = np.random.default_rng(12345)


def random_modes(scale, kmax=10):
    ks = list(range(4, kmax + 1, 2))
    return [(k, scale * rng.normal() / k**2, scale * rng.normal() / k**2) for k in ks]


print("(1) first variation (Lemma L): d/dt Phi_lam(K_t) vs formula")
body0 = random_modes(0.02)
for lam in [0.1, 0.4]:
    th = np.linspace(0, np.pi, 7, endpoint=False) + 0.1
    t0, eps = 0.6, 1e-5
    Bp, Bm, B0 = Body(body0, t0 + eps), Body(body0, t0 - eps), Body(body0, t0)
    fd = (Bp.Phi(th, lam) - Bm.Phi(th, lam)) / (2 * eps)
    vv = Body(body0, 1.0).v(th)
    ht = B0.h(th)
    a = B0.beta(th, lam * ht)
    bb = B0.beta(th, -lam * ht)
    x, w = leggauss(80)
    integ = np.zeros_like(th)
    for i in range(len(th)):
        beta = 0.5 * (bb[i] - a[i]) * x + 0.5 * (bb[i] + a[i])
        integ[i] = 0.5 * (bb[i] - a[i]) * np.sum(w * Body(body0, 1.0).v(beta) * B0.r(beta))
    formula = 0.5 * B0.ell(th, lam * ht) * vv + integ / (2 * lam)
    print(f"   lam={lam}: max |fd - formula| = {np.max(np.abs(fd - formula)):.2e}  (|formula| ~ {np.max(np.abs(formula)):.2e})")

print("(2) Prop C': ratio ||N||_L2 / ((d2/lam^2) W)   [proved: <= K = 1.587 (lam<=0.4), 2.374 (lam<=0.5)]")
nth = 128
th = np.arange(nth) * np.pi / nth
worst = 0.0
for trial in range(12):
    lam = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5][trial % 6]
    modes = random_modes(1.0, kmax=[8, 12, 16][trial % 3])
    B1 = Body(modes)
    d2 = B1.dnorm(2)
    c0 = 0.63 if lam <= 0.4 else 0.42
    scale = min(0.01, c0 * lam**2) / d2 * 0.9
    modes = [(k, a * scale, b * scale) for k, a, b in modes]
    Bv = Body(modes)
    d2 = Bv.dnorm(2)
    x, w = leggauss(64)
    s = 0.5 * (x + 1)
    PhiB = 0.5 * np.sum(w * 2 * np.sqrt(1 - (lam * s)**2)) * 0.5
    vhat = {}
    Lv = np.zeros(nth)
    for k, a, b in modes:
        Lv += mult(k, lam) * (a * np.cos(k * th) + b * np.sin(k * th))
    N = Bv.Phi(th, lam) - PhiB - Lv
    NL2 = np.sqrt(np.mean(N**2))
    W = np.sqrt(sum(0.5 * (mult(k, lam) * a)**2 + 0.5 * (mult(k, lam) * b)**2 for k, a, b in modes))
    ratio = NL2 / ((d2 / lam**2) * W)
    worst = max(worst, ratio)
    print(f"   lam={lam:4.2f} d2={d2:.2e} (c0' lam^2={c0*lam**2:.2e})  ||N||={NL2:.3e}  W={W:.3e}  ratio={ratio:.4f}")
print(f"   worst ratio = {worst:.4f}")

print("(3)-(5) Prop A ingredients on random bodies with d4 ~ 0.01")
from propA import chain, defect_constant
Cstar = float(defect_constant("0.01")["Cstar"].b)
nth = 256
th = np.arange(nth) * np.pi / nth
for trial in range(4):
    lam = [0.4, 0.2, 0.4, 0.5][trial]
    modes = random_modes(1.0, kmax=[8, 10, 14, 8][trial])
    B1 = Body(modes)
    sc = 0.0095 / B1.dnorm(4)
    modes = [(k, a * sc, b * sc) for k, a, b in modes]
    Bv = Body(modes)
    d4 = Bv.dnorm(4)
    d2 = Bv.dnorm(2)
    F = Bv.F(th)
    Fp = spec_deriv(F, np.pi, 1)
    Fpp = spec_deriv(F, np.pi, 2)
    h, hp, r = Bv.h(th), Bv.h(th, 1), Bv.r(th)
    q = r * h**3
    e1 = (2 * h * Fp**2 - h * F * Fpp - 2 * hp * F * Fp) / (F**2 * r)
    ps = Bv.beta(th, 0 * th)
    qps = Bv.r(ps) * Bv.h(ps)**3
    idres = np.max(np.abs(q * qps * (1 + e1) / F**4 - 1))
    Fps = Bv.F(ps)
    defect = F - Fps
    dratio = np.max(defect / (Cstar * Fp**2 + 1e-300))
    E = Bv.Ecal(th, lam)
    Ep = spec_deriv(E, np.pi, 1)
    Epp = spec_deriv(E, np.pi, 2)
    E4 = E - Bv.Psi2(th)
    PhiChk = np.max(np.abs(Bv.Phi(th, lam) - F - lam**2 * E))
    out = chain(str(lam), f"{float(d4):.17g}", ncell=200, verbose=False)
    kappa = 0.5 * (q.max() + q.min())
    CS = float(out["CS"].b)
    print(f"   body {trial}: lam={lam}, d4={d4:.4f}, d2={d2:.4f}")
    print(f"      |Phi - F - lam^2 E| = {PhiChk:.1e};  Lemma I residual = {idres:.1e};  min(F - F o psi) = {defect.min():.1e},"
          f" max (F - F o psi)/(C_* F'^2) = {dratio:.3f}")
    print(f"      sup|E'| = {np.max(np.abs(Ep)):.3e} <= B1 = {float(out['B1'].b):.3e};   sup|E''| = {np.max(np.abs(Epp)):.3e} <= B2 = {float(out['B2'].b):.3e}")
    print(f"      osc E4 = {E4.max() - E4.min():.3e} <= {float(out['oscE4'].b):.3e};   d2 = {d2:.3e} <= C_S'||q - kappa|| = {CS * np.max(np.abs(q - kappa)):.3e}")
