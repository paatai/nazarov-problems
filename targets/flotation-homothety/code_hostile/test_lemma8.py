"""Lemma 8: 0 <= F - F o psi <= C_* F'^2 for C^2_+ symmetric bodies (no Radon assumption).
(a) random trigonometric bodies, (b) bodies approaching the disc, (c) radial perturbations of a non-elliptic Radon body.
Reports min of D = F - F o psi, max of D / F'^2, and the constant C_* of Lemma 8."""
import numpy as np
import sympy as sp
from geom import TrigBody, RadonQuarter, Curve, e, ep, det, TWO_PI

rng = np.random.default_rng(7)


def wrap(a):
    return (a + np.pi) % TWO_PI - np.pi


def stats(K, thetas, d=1e-5):
    D, Fp = [], []
    for th in thetas:
        F = K.Phi0(th)
        Fpsi = K.Phi0(K.psi(th))
        D.append(F - Fpsi)
        Fp.append((K.Phi0(th + d) - K.Phi0(th - d)) / (2 * d))
    D, Fp = np.array(D), np.array(Fp)
    return D, Fp


def cstar(rin, R, rmin, rmax):
    b0 = np.arccos(rin / R)
    c0 = np.sin(2 * b0) / (2 * b0)
    L1 = R ** 2 / (rin * rmin)
    return R * rmax * L1 ** 2 / (2 * c0 ** 2 * rin ** 4)


thetas = np.linspace(0.013, np.pi - 0.013, 157)
print("(a) random trigonometric bodies")
for trial in range(6):
    coef = {0: (1.0, 0.0)}
    for k in (2, 4, 6, 8):
        coef[k] = tuple(rng.normal(0, 0.25 / (k * k - 1), 2))
    K = TrigBody(coef)
    tt = np.linspace(0, TWO_PI, 4001)
    rr = np.array([K.r(x) for x in tt])
    if rr.min() <= 0.05:
        continue
    hh = np.array([K.hh(x) for x in tt])
    R = max(np.linalg.norm(K.X(x)) for x in tt)
    Cs = cstar(hh.min(), R, rr.min(), rr.max())
    D, Fp = stats(K, thetas)
    m = Fp ** 2 > 1e-12
    print(f"  trial {trial}: min D = {D.min():+.3e}   max D/F'^2 = {np.max(D[m] / Fp[m] ** 2):.4f}   C_* = {Cs:.2f}")

print("(b) h = 1 + eta*v (v fixed, modes 4,6,8), eta -> 0")
v = {4: (0.3, 0.1), 6: (-0.2, 0.25), 8: (0.1, -0.15)}
for eta in (0.02, 0.01, 0.005, 0.0025):
    coef = {0: (1.0, 0.0)}
    for k, (a, b) in v.items():
        coef[k] = (eta * a, eta * b)
    K = TrigBody(coef)
    D, Fp = stats(K, thetas)
    m = Fp ** 2 > 1e-14
    print(f"  eta={eta:7.4f}: min D = {D.min():+.3e}  max|F'| = {abs(Fp).max():.3e}  max D/F'^2 = {np.max(D[m] / Fp[m] ** 2):.4f}")


class RadialPert(Curve):
    """X_eta(s) = X(s) (1 + eta q(arg X(s))); normal angle from the numerically differentiated tangent."""

    def __init__(self, base, eta, q):
        self.b, self.eta, self.q = base, eta, q

    def alpha(self, s):
        Xs = self.b.X(s)
        return self.b.nu(s) + wrap(np.arctan2(Xs[1], Xs[0]) - self.b.nu(s))

    def X(self, s):
        return self.b.X(s) * (1 + self.eta * self.q(self.alpha(s)))

    def nu(self, s, d=1e-6):
        T = (self.X(s + d) - self.X(s - d)) / (2 * d)
        ang = np.arctan2(T[1], T[0]) - np.pi / 2
        return self.b.nu(s) + wrap(ang - self.b.nu(s))


t = sp.symbols('t')
hG_s = 1 + 0.02 * sp.sin(2 * t) ** 4 * (1 + sp.Rational(7, 10) * sp.cos(2 * t))
K0 = RadonQuarter(sp.lambdify(t, hG_s), sp.lambdify(t, sp.diff(hG_s, t)))
q = lambda a: np.cos(6 * a + 0.3) + 0.5 * np.sin(4 * a)
print("(c) radial perturbations of a non-elliptic Radon body (eps=0.02), eta -> 0")
th_c = np.linspace(0.031, np.pi - 0.031, 61)
for eta in (4e-3, 2e-3, 1e-3, 5e-4):
    K = RadialPert(K0, eta, q)
    D, Fp = stats(K, th_c, d=1e-4)
    m = Fp ** 2 > 1e-14
    print(f"  eta={eta:.1e}: min D = {D.min():+.3e}  max|F'| = {abs(Fp).max():.3e}  max D/F'^2 = {np.max(D[m] / Fp[m] ** 2):.4f}")
