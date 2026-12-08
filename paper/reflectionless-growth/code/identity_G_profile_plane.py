"""Numerical check (evidence only, not proof) for the paper
"Power growth of reflectionless measures for Riesz transforms", Section 13.2(f):
the radial virial identity (10.2) of Lemma 10.1, Main + Cross = Far, for the profile
psi(x) = Psi(|x|), Psi(r) = |G cap [r,inf)|/|G| of (10.5), G a union of intervals (kinked,
non-linear), for the flat measure mu = H^2 on a 2-plane in R^3 at s = 2 (nice and
reflectionless), p = 0, R_Omega = 8.

By symmetry m = 0.  With E, K complete elliptic integrals (scipy: parameter m = k^2):
  main  = 4 pi R  int_0^R Psi(r) E(r/R) r dr          [disc potential V(r) = 4 R E(r/R)]
  cross = 2 pi int_0^R int_0^R r_x r_y E(k) (Psi(r_x)-Psi(r_y))/(r_x-r_y) dr_x dr_y,
          k^2 = 4 r_x r_y/(r_x+r_y)^2                [angular integral of |x-y|^{-3}]
  rhs   = 2 pi int_R^inf g(r) r dr,  g(r) = int Psi(q) q [2E(k)/(r-q) - 2K(k)/(r+q)] dq,
          k^2 = 4 r q/(r+q)^2                        [angular integral of K(x-y).y]
Here main, cross and rhs are Main(psi), Cross(psi) and Far(psi).
The angular formulas are verified by direct quadrature first.
"""
import numpy as np
from scipy.special import ellipe, ellipk
from scipy.integrate import quad

G = [(2.0, 2.4), (3.1, 3.5), (3.8, 4.0)]
lenG = sum(b - a for a, b in G)
R = 8.0  # R_Omega = lambda rho / 2 with lambda = 16, rho = 1
brk = sorted({0.0, R} | {x for ab in G for x in ab})


def Psi(r):
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    for a, b in G:
        out += np.clip(b - np.maximum(r, a), 0, b - a)
    return out / lenG


def check_angular():
    rx, ry = 1.3, 2.9
    a, b = rx ** 2 + ry ** 2, 2 * rx * ry
    k2 = 4 * rx * ry / (rx + ry) ** 2
    J3 = quad(lambda t: (a - b * np.cos(t)) ** -1.5, 0, 2 * np.pi, limit=200)[0]
    J3f = 4 * ellipe(k2) / ((rx - ry) ** 2 * (rx + ry))
    r, q = 9.0, 3.3
    I = quad(lambda t: (r * q * np.cos(t) - q * q) * (r * r + q * q - 2 * r * q * np.cos(t)) ** -1.5,
             0, 2 * np.pi, limit=200)[0]
    k2 = 4 * r * q / (r + q) ** 2
    If = 2 * ellipe(k2) / (r - q) - 2 * ellipk(k2) / (r + q)
    Rr, x0 = 8.0, 3.0
    V = quad(lambda rho: rho * quad(lambda t: (x0 * x0 + rho * rho - 2 * x0 * rho * np.cos(t)) ** -0.5,
                                    0, 2 * np.pi, limit=200)[0], 0, Rr, points=[x0], limit=200)[0]
    Vf = 4 * Rr * ellipe((x0 / Rr) ** 2)
    return J3 / J3f - 1, I / If - 1, V / Vf - 1


def gl(a, b, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (a + b), 0.5 * (b - a) * w


def main_term(n=400):
    tot = 0.0
    for a, b in zip(brk[:-1], brk[1:]):
        x, w = gl(a, b, n)
        tot += np.sum(w * Psi(x) * ellipe((x / R) ** 2) * x)
    return 4 * np.pi * R * tot


def cross_term(n=240):
    tot = 0.0
    for a, b in zip(brk[:-1], brk[1:]):
        x, wx = gl(a, b, n)
        for c, d in zip(brk[:-1], brk[1:]):
            y, wy = gl(c, d, n)
            X, Y = np.meshgrid(x, y, indexing="ij")
            num = Psi(X) - Psi(Y)
            den = X - Y
            with np.errstate(invalid="ignore", divide="ignore"):
                q = np.where(np.abs(den) > 1e-14, num / den, 0.0)
            k2 = 4 * X * Y / (X + Y) ** 2
            f = X * Y * ellipe(np.minimum(k2, 1.0)) * q
            tot += wx @ f @ wy
    return 2 * np.pi * tot


def g_of_r(r, n=200):
    tot = 0.0
    for a, b in zip(brk[:-1], brk[1:]):
        if a >= 4.0:
            break
        q, w = gl(a, b, n)
        k2 = 4 * r * q / (r + q) ** 2
        tot += np.sum(w * Psi(q) * q * (2 * ellipe(k2) / (r - q) - 2 * ellipk(k2) / (r + q)))
    return tot


def rhs_term(n=200):
    # r = R/u, dr = R/u^2 du, u in (0,1]
    u, w = gl(0.0, 1.0, n)
    vals = np.array([g_of_r(R / uu) * (R / uu) * R / uu ** 2 for uu in u])
    return 2 * np.pi * np.sum(w * vals)


if __name__ == "__main__":
    e1, e2, e3 = check_angular()
    lines = [f"angular/disc formulas, relative errors: J3 {e1:.2e}, K.y kernel {e2:.2e}, disc potential {e3:.2e}"]
    res = {}
    for n in [120, 240, 400]:
        mt, ct, rt = main_term(2 * n), cross_term(n), rhs_term(n)
        res[n] = (mt, ct, rt)
        lines.append(f"n={n:4d}: main={mt:.10f} cross={ct:.10f} main+cross={mt + ct:.10f} rhs={rt:.10f}"
                     f"  rel.diff={(mt + ct - rt) / abs(mt):.2e}")
    # cross(n) ~ cross_inf + c/n (diagonal/kink blocks): Richardson from n = 240, 400
    c = (res[400][1] - res[240][1]) / (1 / 400 - 1 / 240)
    cinf = res[400][1] - c / 400
    lines.append(f"Richardson: cross_inf={cinf:.8f} (c={c:.3f}); main+cross_inf-rhs = "
                 f"{res[400][0] + cinf - res[400][2]:.3e} (relative to main {(res[400][0] + cinf - res[400][2]) / res[400][0]:.2e})")
    print("\n".join(lines))
