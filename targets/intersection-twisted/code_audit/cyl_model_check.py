"""Hostile-audit check (evidence only) of the leading-order cylinder/disc model, constructor A section 6.5(c).

(1) Exact thin-limit section profile versus the model.  For Z = Z(r, l) (radius r, half-length l) and u near the
    equator, with tau = l|u_n| / (r|u'|),
        rho_{IZ}(u) / omega_{n-1} = r^{n-2} l G(tau),   G = F/tau,
        F(tau) = (omega_{n-2}/omega_{n-1}) int_{-min(tau,1)}^{min(tau,1)} (1 - s^2)^{(n-2)/2} ds,
    while the model uses min(kappa, 1/tau), kappa = G(0) = 2 omega_{n-2}/omega_{n-1}.
    Leading-order first step from B u Z at fixed V = r^{n-1} l, r -> 0:
        E_1 = 2 (|S^{n-2}|/|S^{n-1}|) (omega_n / (2 omega_{n-1}))^{n-1} (int_0^oo G^n) E_0^{n-1}
    (n = 3: E_1 = (4/9) (int G^3) E_0^2; the model's constant is 32/(3 pi^2)).

(2) Direct n = 3 computation of E_0, E_1 for K = B_3 u Z(r, l), l = E0/(1.5 r^2) (the convention of code_A/orbit_axi.py),
    using the exact section area of the union (1D integrals), for r -> 0.

(3) Shape of I(Z): radius as a function of height (a disc with a rim bulging by the factor kappa, not a uniform disc).

Single-threaded numpy/scipy.
"""
import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy import integrate, special


def omega(k):
    return np.pi ** (k / 2) / special.gamma(k / 2 + 1)


def sphere_area(k):  # |S^{k}| (k-dimensional sphere in R^{k+1})
    return (k + 1) * omega(k + 1)


def F(tau, n):
    m = min(tau, 1.0)
    val, _ = integrate.quad(lambda s: (1 - s * s) ** ((n - 2) / 2), -m, m, epsabs=1e-14, epsrel=1e-13)
    return omega(n - 2) / omega(n - 1) * val


def G(tau, n):
    if tau == 0:
        return 2 * omega(n - 2) / omega(n - 1)
    return F(tau, n) / tau


def part1():
    print("(1) thin-limit profile constants")
    for n in (3, 4, 5):
        kappa = 2 * omega(n - 2) / omega(n - 1)
        I01, _ = integrate.quad(lambda t: G(t, n) ** n, 0, 1, epsabs=1e-13, epsrel=1e-12, limit=200)
        exact = I01 + 1.0 / (n - 1)
        model = kappa ** (n - 1) * n / (n - 1)
        pref = 2 * sphere_area(n - 2) / sphere_area(n - 1) * (omega(n) / (2 * omega(n - 1))) ** (n - 1)
        worst = min(G(t, n) / min(kappa, 1 / t) for t in np.linspace(1e-6, 1, 20001))
        frac = I01 / exact
        print(f"  n={n}: kappa={kappa:.6f}  int_0^oo G^n = {exact:.6f}  model int min(kappa,1/tau)^n = {model:.6f}"
              f"  ratio = {exact / model:.4f}")
        print(f"        first-step constant E_1/E_0^(n-1): exact {pref * exact:.6f}  vs model {pref * model:.6f};"
              f"  min_tau G/model = {worst:.4f};  volume fraction of I(Z) in the 'truncation' range tau<1: {frac:.3f}")
    print(f"  (n=3 model constant 32/(3 pi^2) = {32 / (3 * np.pi ** 2):.6f})")


# ---------------------------------------------------------------------------- (2) direct n = 3 computation
GL_X, GL_W = np.polynomial.legendre.leggauss(600)


def rho_union(c, r, ell):
    """Area of (B_3 u Z(r, ell)) cap u^perp, |u_3| = c (0 <= c < 1); exact up to 1D quadrature in b = r sin(theta)."""
    s = np.sqrt(1 - c * c)
    th = 0.5 * np.pi * GL_X
    w = 0.5 * np.pi * GL_W
    b = r * np.sin(th)
    jac = r * np.cos(th)
    Ab = (r * np.cos(th)) / c if c > 0 else np.full_like(th, np.inf)
    L = ell / s
    Sb = np.sqrt(1 - b * b)
    integrand = np.minimum(Ab, L) - np.minimum(Ab, Sb)
    return np.pi + 2 * np.sum(w * jac * integrand)


def E_pair(r, E0target):
    ell = E0target / (1.5 * r * r)
    volB = 4 * np.pi / 3
    vBZ = 4 * np.pi / 3 * (1 - (1 - r * r) ** 1.5)
    E0 = (2 * np.pi * r * r * ell - vBZ) / volB
    # excess of (1/3) int rho^3 over the ball value; integrand vanishes for c beyond ~ r
    cmax = 1.2 * r
    y = np.linspace(np.log(1e-13 * r), np.log(cmax), 6001)
    cs = np.exp(y)
    vals = np.array([rho_union(c, r, ell) ** 3 - np.pi ** 3 for c in cs])
    excess = integrate.simpson(vals * cs, x=y) + cs[0] * vals[0]
    volIK = (2 * np.pi / 3) * 2 * (np.pi ** 3 + excess)  # (1/3) * 2pi * 2 * int_0^1 rho^3 dc
    volIB = (4 * np.pi / 3) * np.pi ** 3
    return E0, volIK / volIB - 1, ell


def part2():
    print("\n(2) direct n=3 computation for K = B_3 u Z(r, l), l = E0/(1.5 r^2):  E_1 = |IK|/|IB| - 1")
    I01, _ = integrate.quad(lambda t: G(t, 3) ** 3, 0, 1, epsabs=1e-13, epsrel=1e-12, limit=200)
    c_exact = 4 / 9 * (I01 + 0.5)
    c_model = 32 / (3 * np.pi ** 2)
    print(f"  leading-order constants: exact (4/9) int G^3 = {c_exact:.6f};  model 32/(3 pi^2) = {c_model:.6f}")
    print(f"  {'r':>8s} {'E0':>8s} {'E1':>9s} {'E1/E0^2':>9s} {'model E1':>9s} {'exact-LO E1':>11s}")
    for E0t in (0.6, 0.925):
        for r in (0.1, 0.03, 0.01, 0.003, 0.001, 0.0003):
            E0, E1, ell = E_pair(r, E0t)
            print(f"  {r:8.4f} {E0:8.4f} {E1:9.5f} {E1 / E0 ** 2:9.5f} {c_model * E0 ** 2:9.5f} {c_exact * E0 ** 2:11.5f}")


def part3():
    print("\n(3) shape of I(Z)/omega_2 for thin Z (n=3), in units: radius / (r l), height / r^2")
    print("    height = r^2 F(tau), radius = r l G(tau) (tau in (0,1)); top face at height r^2 for tau >= 1")
    kappa = 4 / np.pi
    for t in (0.0, 0.2, 0.4, 0.6, 0.785, 0.9, 1.0):
        print(f"    tau={t:5.3f}: height {F(t, 3) if t > 0 else 0.0:6.4f}   radius {G(t, 3):6.4f}"
              f"   (model disc D(kappa r l, r^2): radius {kappa:6.4f} at every height in [0, 1])")


if __name__ == "__main__":
    part1()
    part2()
    part3()
