"""Hostile audit B (evidence only): the dbar-glued jump function S of constructor_B.md, Lemma 2.1, built explicitly.

chi: the standard even C^infinity cut-off (exp(-1/t) gluing), 1 on |y| <= 2pi/3, 0 on |y| >= 4pi/3, max|chi'| = 0.955 <= 1.
g(w) = (i/2) chi'(Im w) (s(w) - sgn Im w),  s = erf(-2iA sinh(w/2)),
v(z) = (1/pi) int g(w)/(z - w) dm(w)   (midpoint rule, step h, with a Gaussian subtraction at the singularity:
        int exp(-|w-z|^2/d^2)/(z-w) dm(w) = 0 by radial symmetry),
S = chi s + (1-chi) sgn - v.
Tests: (1) |v|, |z v| versus the claimed 0.88 e^{-3A^2}/A and 4.9 e^{-3A^2}/A; (2) holomorphy of S (mean-value / Cauchy test on
circles crossing the gluing layer: S passes, chi s + (1-chi) sgn fails by the expected amount); (3) S odd, S(conj z) = -conj S(z);
(4) (S1) |z||S - sgn Im z| <= eta_A on |Im z| >= pi/2; (5) (S2) on the imaginary axis; (6) size of S - s on |z| <= rho (the
docstring of code_B/kinked_sign.py says the correction is < 1e-10 there).
Usage: python3 jump_S.py A [h]
Single-threaded numpy/scipy.
"""
import math
import sys

import numpy as np
from scipy.special import erfc, erf

PI = math.pi


def chi(y):
    y = np.abs(np.asarray(y, dtype=float))
    t = (4 * PI / 3 - y) / (2 * PI / 3)
    out = np.where(t >= 1, 1.0, 0.0)
    m = (t > 0) & (t < 1)
    tm = t[m] if np.ndim(t) else t
    a = np.exp(-1 / tm)
    b = np.exp(-1 / (1 - tm))
    if np.ndim(t):
        out[m] = a / (a + b)
        return out
    return float(a / (a + b)) if m else float(out)


def chi_prime(y):
    y = np.asarray(y, dtype=float)
    t = (4 * PI / 3 - np.abs(y)) / (2 * PI / 3)
    out = np.zeros_like(y)
    m = (t > 0) & (t < 1)
    tm = t[m]
    a = np.exp(-1 / tm)
    b = np.exp(-1 / (1 - tm))
    dh = a * b * (1 / tm ** 2 + 1 / (1 - tm) ** 2) / (a + b) ** 2
    out[m] = -np.sign(y[m]) * dh / (2 * PI / 3)
    return out


def s_val(z, A):
    return erf(-2j * A * np.sinh(z / 2))


def s_minus_sgn(z, A):
    Z = -2j * A * np.sinh(z / 2)
    return np.where(z.imag > 0, -erfc(Z), erfc(-Z))


class JumpS:
    def __init__(self, A, h=0.01, X=7.0, margin=0.3, delta=0.05):
        self.A, self.h, self.delta = A, h, delta
        xs = np.arange(-X + h / 2, X, h)
        yl = np.arange(2 * PI / 3 - margin + h / 2, 4 * PI / 3 + margin, h)
        ys = np.concatenate([-yl[::-1], yl])
        XX, YY = np.meshgrid(xs, ys)
        W = XX + 1j * YY
        G = np.zeros_like(W)
        msk = (np.abs(YY) > 2 * PI / 3) & (np.abs(YY) < 4 * PI / 3)
        G[msk] = 0.5j * chi_prime(YY[msk]) * s_minus_sgn(W[msk], A)
        self.W = W.ravel()
        self.G = G.ravel()
        self.dA = h * h
        self.l1 = np.sum(np.abs(self.G)) * self.dA
        self.linf = np.max(np.abs(self.G))

    def g_at(self, z):
        z = complex(z)
        if 2 * PI / 3 < abs(z.imag) < 4 * PI / 3:
            return complex(0.5j * chi_prime(np.array([z.imag]))[0] * s_minus_sgn(np.array([z]), self.A)[0])
        return 0j

    def v(self, z):
        z = complex(z)
        d = z - self.W
        gz = self.g_at(z)
        with np.errstate(divide="ignore", invalid="ignore"):
            num = self.G - gz * np.exp(-np.abs(d) ** 2 / self.delta ** 2)
            terms = num / d
        terms[~np.isfinite(terms)] = 0
        return np.sum(terms) * self.dA / PI

    def H(self, z):
        """chi s + (1 - chi) sgn (smooth, not holomorphic)."""
        z = complex(z)
        c = chi(z.imag)
        sg = 1.0 if z.imag > 0 else (-1.0 if z.imag < 0 else 0.0)
        if c == 1.0:
            return complex(s_val(np.array([z]), self.A)[0])
        if c == 0.0:
            return sg
        return complex(sg + c * s_minus_sgn(np.array([z]), self.A)[0])

    def S(self, z):
        return self.H(z) - self.v(z)


def main():
    A = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01
    J = JumpS(A, h)
    e3 = math.exp(-3 * A * A) / A
    eta = (2.2 * math.exp(-2 * A * A) + 4.9 * math.exp(-3 * A * A)) / A
    print(f"A={A} h={h}: ||g||_inf = {J.linf:.3e} (bound {0.163*e3:.3e}), ||g||_1 = {J.l1:.3e} (bound {1.71*e3/A:.3e}); eta_A = {eta:.4e}")
    # quadrature check: compare h and h/2 at a few points
    if h >= 0.01:
        J2 = JumpS(A, h / 2)
        pts = [0.0 + 0.5j, 1.0 + 2.2j, -0.3 + 3.0j, 2.0 + 4.0j, 0.1 + 1.9j]
        diff = max(abs(J.v(p) - J2.v(p)) for p in pts)
        print(f"  quadrature: max |v_h - v_(h/2)| at 5 points = {diff:.2e} (|v| there up to {max(abs(J2.v(p)) for p in pts):.2e})")
    # (1) sup |v| and sup |z v| on a grid of the plane (|x| <= 12, |y| <= 8)
    vmax, zvmax = 0.0, 0.0
    for x in np.linspace(-12, 12, 49):
        for y in np.linspace(-8, 8, 65):
            z = complex(x, y)
            vv = abs(J.v(z))
            vmax = max(vmax, vv)
            zvmax = max(zvmax, abs(z) * vv)
    print(f"  (1) max |v| = {vmax:.3e} (claimed <= {0.88*e3:.3e});  max |z v| = {zvmax:.3e} (claimed <= {4.9*e3:.3e})")
    # (2) holomorphy: mean value over circles crossing the gluing layer
    for z0, R in [(0.3 + 2.4j, 0.9), (-1.0 + 3.6j, 1.2), (0.0 - 2.9j, 1.0), (2.5 + 2.0j, 0.8)]:
        th = np.linspace(0, 2 * PI, 400, endpoint=False)
        ring = z0 + R * np.exp(1j * th)
        mS = np.mean([J.S(w) for w in ring])
        mH = np.mean([J.H(w) for w in ring])
        print(f"  (2) circle z0={z0}, R={R}: |mean(S) - S(z0)| = {abs(mS - J.S(z0)):.2e};  |mean(H) - H(z0)| = {abs(mH - J.H(z0)):.2e}")
    # (3) symmetries
    err_odd = err_ref = 0.0
    rng = np.random.default_rng(3)
    for _ in range(40):
        z = complex(rng.uniform(-4, 4), rng.uniform(-4, 4))
        Sz = J.S(z)
        err_odd = max(err_odd, abs(J.S(-z) + Sz))
        err_ref = max(err_ref, abs(J.S(z.conjugate()) + Sz.conjugate()))
    print(f"  (3) max |S(-z) + S(z)| = {err_odd:.2e};  max |S(conj z) + conj S(z)| = {err_ref:.2e}")
    # (4) (S1)
    worst, arg = 0.0, None
    for y in list(np.linspace(PI / 2, 3 * PI, 41)) + [2 * PI / 3, 4 * PI / 3]:
        for x in np.linspace(-15, 15, 121):
            for sgn in (1, -1):
                z = complex(x, sgn * y)
                val = abs(z) * abs(J.S(z) - sgn)
                if val > worst:
                    worst, arg = val, z
    print(f"  (4) (S1): max |z||S - sgn Im z| on |Im z| in [pi/2, 3pi], |x|<=15 = {worst:.3e} at {arg}  (eta_A = {eta:.3e}); ratio {worst/eta:.3f}")
    # (5) (S2)
    w2 = 0.0
    for y in np.linspace(0.0, PI / 2, 81):
        lhs = abs(J.S(1j * y) - 1)
        rhs = math.erfc(2 * A * y / PI) + 0.9 * e3
        w2 = max(w2, lhs / rhs)
    print(f"  (5) (S2): max |S(iy) - 1| / (erfc(2Ay/pi) + 0.9 e^(-3A^2)/A) on [0, pi/2] = {w2:.4f} (<= 1)")
    # (6) S - s on |z| <= rho
    for rho in (3.0, 3.8):
        m = 0.0
        for r in np.linspace(0.2, rho, 12):
            for t in np.linspace(0, 2 * PI, 48, endpoint=False):
                z = r * complex(math.cos(t), math.sin(t))
                m = max(m, abs(J.S(z) - complex(s_val(np.array([z]), A)[0])))
        print(f"  (6) max |S - s| on |z| <= {rho} = {m:.3e}")


if __name__ == "__main__":
    main()
