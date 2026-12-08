"""Numerical check (evidence only, not proof) for the paper
"Isolated clusters and gaps in reflectionless measures for Riesz transforms":
identity (7.2) of Proposition 7.1 on flat reflectionless measures, where both sides can be
computed independently.

Case s = 1: mu = H^1 on a line (reflectionless for the 1-Riesz transform).
Case s = 2: mu = H^2 on a 2-plane (reflectionless for the 2-Riesz transform).
Both computations are intrinsic to the line or plane.
The centre p is at height h above the flat set; psi, m, F, Omega as in Proposition 7.1.

(7.2):  1/4 ∬_{Ω²}|x−y|^{1−s}(ψx+ψy) + 1/4 ∬_{Ω²}|x−y|^{−s−1}(|x−m|²−|y−m|²)(ψx−ψy)
        = ∫_{|x−p|>ρ2/2} R(Fµ)(x) dµ(x).
By symmetry m = foot point of p (taken as origin).
"""
import numpy as np
from scipy import integrate
from scipy.special import ellipe

rho, h, rho2 = 1.0, 0.5, 10.0
L = np.sqrt(rho2 ** 2 / 4 - h ** 2)  # Omega ∩ flat set = {|x| <= L}
a1 = np.sqrt(max(rho ** 2 - h ** 2, 0.0))  # psi = 1 for |x| <= a1
a2 = np.sqrt(4 * rho ** 2 - h ** 2)  # psi = 0 for |x| >= a2


def psi(r):
    r = np.abs(r)
    return np.clip(2.0 - np.sqrt(r * r + h * h) / rho, 0.0, 1.0)


def case_s1():
    # line: x, y in [-L, L]; K(x-y) along the line = 1/(x-y)
    brk = [-a2, -a1, a1, a2]
    I_psi = integrate.quad(psi, -a2, a2, points=brk[1:3], limit=200)[0]
    lhs1 = 0.25 * (2 * (2 * L) * I_psi)  # 1/4 ∬ (ψx+ψy) = 1/4 * 2 * |Ω| * ∫ψ

    def inner(x):
        def g(y):
            if abs(x - y) < 1e-14:
                return 0.0
            return (x + y) * (psi(x) - psi(y)) / (x - y)

        pts = sorted(set([p for p in brk + [x] if -L < p < L]))
        return integrate.quad(g, -L, L, points=pts, limit=400)[0]

    pts_x = sorted(set([p for p in brk if -L < p < L]))
    lhs2 = 0.25 * integrate.quad(inner, -L, L, points=pts_x, limit=400)[0]

    # RHS: ∫_{|x|>L} ∫ yψ(y)/(x−y) dy dx, computed by direct 2-D quadrature
    def RF(x):
        return integrate.quad(lambda y: y * psi(y) / (x - y), -a2, a2, points=[-a1, a1], limit=200)[0]

    rhs = integrate.quad(RF, L, np.inf, limit=400)[0] + integrate.quad(RF, -np.inf, -L, limit=400)[0]
    return lhs1, lhs2, rhs


def case_s2():
    # plane, radial psi.  x=(r,0), y=(t cos φ, t sin φ).
    I2 = integrate.quad(lambda t: 2 * np.pi * t * psi(t), 0, a2, points=[a1], limit=200)[0]

    # lhs1 = 1/2 ∫_D ψ(x) ∫_D |x−y|^{-1} dy dx;  ∫_D |x−y|^{-1} dy = 4 L E(r/L)  (|x|=r<L)
    def pot_disc(r):
        return 4 * L * ellipe((r / L) ** 2)  # scipy ellipe takes parameter m=k^2

    lhs1 = 0.5 * integrate.quad(lambda r: 2 * np.pi * r * psi(r) * pot_disc(r), 0, a2, points=[a1], limit=200)[0]

    # lhs2 = 1/4 ∬ |x−y|^{-3}(|x|²−|y|²)(ψx−ψy) = 2π ∬ r t E(k)(ψ(r)−ψ(t))/(r−t) dr dt,
    # k = 2 sqrt(rt)/(r+t), using ∫_0^{2π} dφ/(r²+t²−2rt cos φ)^{3/2} = 4E(k)/((r+t)(r−t)²).
    def integrand(t, r):
        if abs(r - t) < 1e-13:
            return 0.0
        k2 = 4 * r * t / (r + t) ** 2
        return r * t * ellipe(k2) * (psi(r) - psi(t)) / (r - t)

    brk = [a1, a2]

    def inner(r):
        pts = sorted(set([p for p in brk + [r] if 0 < p < L]))
        return integrate.quad(lambda t: integrand(t, r), 0, L, points=pts, limit=400)[0]

    lhs2 = 2 * np.pi * integrate.quad(inner, 0, L, points=brk, limit=400)[0]

    # RHS = 2π ∫_L^∞ r R(Fµ)(r) dr,  R(Fµ)(r) = ∫ tψ(t) ∫ (r t cos φ − t²)/(r²+t²−2rt cos φ)^{3/2} dφ dt
    def ang(r, t):
        f = lambda ph: (r * t * np.cos(ph) - t * t) / (r * r + t * t - 2 * r * t * np.cos(ph)) ** 1.5
        return integrate.quad(f, 0, 2 * np.pi, limit=200)[0]

    def RF(r):
        return integrate.quad(lambda t: t * psi(t) * ang(r, t), 0, a2, points=[a1], limit=200)[0]

    rhs = 2 * np.pi * integrate.quad(lambda r: r * RF(r), L, np.inf, limit=200)[0]
    return lhs1, lhs2, rhs, I2


if __name__ == "__main__":
    l1, l2, r = case_s1()
    print("s=1 line : LHS1=%.10f LHS2=%.10f LHS=%.10f RHS=%.10f diff=%.2e" % (l1, l2, l1 + l2, r, l1 + l2 - r))
    l1, l2, r, I2 = case_s2()
    print("s=2 plane: LHS1=%.10f LHS2=%.10f LHS=%.10f RHS=%.10f diff=%.2e" % (l1, l2, l1 + l2, r, l1 + l2 - r))
