"""Numerical checks for Section 4 (arithmetic progressions; Theorem A and the sharper constant (9/8)^(1/4)).

For steps delta in (0, 2*pi/3) and a = cos(3*delta/4):
  (1) the density w_a has mass 1 and first moment int e^{-i theta} dmu = -a;
  (2) the polynomials of the recursion phi_{n+1} = (z phi_n + a phi_n^*)/rho agree with the closed formula and are
      orthonormal for w_a dtheta/2pi;
  (3) on the middle third, |phi_n|^2 <= (1-a)s/(s-a) <= B_delta^2 < 9/8, and sup |phi_n| <= (7/3)^(1/2);
  (4) the transplanted weight W satisfies m_delta <= W on I and W <= M_delta, with the closed forms and the universal
      bounds 4 sqrt(3)/(3 pi^2) <= m_delta, M_delta <= 4/(3 pi); the constants of Theorem A and of the sharper
      proposition are evaluated;
  (5) the limits delta -> 0 (semicircle weight, Chebyshev polynomials U_n) and delta -> 2 pi/3 (weight 1/3).
Evidence only; nothing in the paper depends on it.  Run:  nice -n 10 python3 check_ap_construction.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import time
import numpy as np

T0 = time.time()
OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_ap_construction_output.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


DELTAS = [1e-4, 1e-3, 1e-2, 0.1, 0.3, 0.5, 1.0, 1.5, 2.0, 2.09, 2 * np.pi / 3 - 1e-6]


def params(d):
    beta = 1.5 * d
    a = np.cos(0.75 * d)
    rho = np.sin(0.75 * d)
    oma = 2 * np.sin(0.375 * d) ** 2          # 1 - a, computed without cancellation
    c = np.cos(0.25 * d)
    return beta, a, rho, oma, c


def S_of_psi(psi, beta):
    # (s^2 - a^2)^(1/2) with s = cos(psi/2), a = cos(beta/2):  cos^2 u - cos^2 v = sin(v+u) sin(v-u)
    return np.sqrt(np.maximum(np.sin((beta + psi) / 2) * np.sin((beta - psi) / 2), 0.0))


def w_a(psi, d):
    beta, a, rho, oma, c = params(d)
    return S_of_psi(psi, beta) / (oma * np.cos(psi / 2))


def phi_formula(ns, psi, d):
    """phi_n(e^{i theta}), theta = pi + psi, from the closed formula; rows n in ns, columns psi."""
    beta, a, rho, oma, c = params(d)
    s = np.cos(psi / 2)
    sink = S_of_psi(psi, beta) / rho
    cosk = -np.sin(psi / 2) / rho
    k = np.arctan2(sink, cosk)
    n = np.asarray(ns, dtype=float)[:, None]
    val = np.cos(n * k) + np.sin(n * k) / sink * (a * cosk + 1j * oma * s / rho)
    return np.exp(1j * n * (np.pi + psi) / 2) * val


def phi_recursion(nmax, psi, d):
    beta, a, rho, oma, c = params(d)
    z = np.exp(1j * (np.pi + psi))
    p = np.ones_like(z)
    ps = np.ones_like(z)
    out = [p]
    for _ in range(nmax):
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
        out.append(p)
    return np.array(out)


def arc_quadrature(d, M=1200):
    """Nodes psi in (-beta, beta) and weights for int F dmu_a, via psi = beta sin(phi) (smooth integrand)."""
    beta = params(d)[0]
    t, wgl = np.polynomial.legendre.leggauss(M)
    phi = t * np.pi / 2
    psi = beta * np.sin(phi)
    wts = w_a(psi, d) * beta * np.cos(phi) * wgl * (np.pi / 2) / (2 * np.pi)
    return psi, wts


say("check_ap_construction.py -- Section 4 (arithmetic progressions)")
say("=" * 100)

# ---------------------------------------------------------------------------------------------------------------
say("(1)-(2) mass, first moment, orthonormality (n < 60), formula vs recursion (n <= 300)")
say(f"{'delta':>12} {'mass-1':>10} {'c1+a':>10} {'max|G-I|':>10} {'max|rec-formula|':>17}")
for d in DELTAS:
    psi, wts = arc_quadrature(d)
    beta, a, rho, oma, c = params(d)
    mass = wts.sum()
    c1 = np.sum(np.exp(-1j * (np.pi + psi)) * wts)
    F = phi_formula(range(60), psi, d)
    G = (F * wts) @ F.conj().T
    err_g = np.abs(G - np.eye(60)).max()
    psi_mid = np.linspace(-0.95 * beta, 0.95 * beta, 301)
    R = phi_recursion(300, psi_mid, d)
    Fm = phi_formula(range(301), psi_mid, d)
    err_r = (np.abs(R - Fm) / np.maximum(1, np.abs(Fm))).max()
    say(f"{d:12.6g} {mass - 1:10.2e} {abs(c1 + a):10.2e} {err_g:10.2e} {err_r:17.2e}")
say("(For small delta the double-precision recursion loses accuracy like 1/rho^2; the formula is used below.)")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(3) middle third |theta - pi| <= delta/2: sup over n < 3000 and 2001 points of |phi_n| versus the bounds")
say(f"{'delta':>12} {'max|cos k|':>10} {'h(a)^1/2':>9} {'sup|phi_n|':>11} {'B_delta':>9} {'(9/8)^1/2':>9} "
    f"{'max |phi|^2/((1-a)s/(s-a))':>27}")
SUPS = {}
for d in DELTAS:
    beta, a, rho, oma, c = params(d)
    psi = np.linspace(-d / 2, d / 2, 2001)
    s = np.cos(psi / 2)
    s_minus_a = 2 * np.sin((beta + psi) / 4) * np.sin((beta - psi) / 4)
    lam = oma * s / s_minus_a
    sup = 0.0
    ratio = 0.0
    for n0 in range(0, 3000, 250):
        P = np.abs(phi_formula(range(n0, n0 + 250), psi, d)) ** 2
        sup = max(sup, P.max())
        ratio = max(ratio, (P / lam).max())
    sup = np.sqrt(sup)
    SUPS[d] = sup
    c_minus_a = 2 * np.sin(d / 2) * np.sin(d / 4)
    B = np.sqrt(oma * c / c_minus_a)
    h = 1 + a * a / 3 + (4 / 3) * oma / (1 + a)
    cosk_max = np.sin(d / 4) / rho
    say(f"{d:12.6g} {cosk_max:10.6f} {np.sqrt(h):9.6f} {sup:11.6f} {B:9.6f} {np.sqrt(9 / 8):9.6f} {ratio:27.12f}")
say(f"(7/3)^(1/2) = {np.sqrt(7 / 3):.6f}")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(4) weight bounds and constants")
m_univ = 4 * np.sqrt(3) / (3 * np.pi ** 2)
M_univ = 4 / (3 * np.pi)
CA = max(np.sqrt(M_univ / m_univ), np.sqrt(7 / 3) * (m_univ * M_univ) ** 0.25)
say(f"universal m = 4 sqrt3/(3 pi^2) = {m_univ:.6f}, M = 4/(3 pi) = {M_univ:.6f}, M/m = {M_univ / m_univ:.6f} "
    f"(pi/sqrt3 = {np.pi / np.sqrt(3):.6f})")
say(f"Theorem A: C = max{{(M/m)^1/2, (7/3)^1/2 (mM)^1/4}} = max{{{np.sqrt(M_univ / m_univ):.6f}, "
    f"{np.sqrt(7 / 3) * (m_univ * M_univ) ** 0.25:.6f}}} = {CA:.6f}")
say(f"{'delta':>12} {'min_I W':>9} {'m_delta':>9} {'max W':>9} {'M_delta':>9} {'(M/m)^2':>9} {'closed':>9} "
    f"{'B^2':>9} {'closed1':>9} {'closed2':>9} {'B^2 M':>8} {'C_delta':>9} {'C_actual':>9}")
for d in DELTAS:
    beta, a, rho, oma, c = params(d)
    xI = np.linspace(0, 1, 4001)
    x3 = np.linspace(-1, 2, 12001)
    W_I = d / (2 * np.pi) * w_a(d * (xI - 0.5), d)
    W_3 = d / (2 * np.pi) * w_a(d * (x3 - 0.5), d)
    m_d = d / (2 * np.pi) * np.sqrt(np.sin(d) * np.sin(d / 2)) / (oma * c)
    M_d = d / (2 * np.pi) / np.tan(3 * d / 8)
    y = c * c
    ratio2 = (M_d / m_d) ** 2
    closed = (4 * y - 1) ** 2 / (8 * (2 * y - 1))
    c_minus_a = 2 * np.sin(d / 2) * np.sin(d / 4)
    B2 = oma * c / c_minus_a
    cl1 = 0.5 * (np.sin(3 * d / 8) / np.sin(d / 4)) ** 2
    u = np.cos(d / 8)
    cl2 = 0.5 * (2 * u - 1 / (2 * u)) ** 2
    Cd = max(np.sqrt(M_d / m_d), np.sqrt(B2) * (m_d * M_d) ** 0.25)
    Cact = max(np.sqrt(M_d / m_d), SUPS[d] * (m_d * M_d) ** 0.25)
    say(f"{d:12.6g} {W_I.min():9.6f} {m_d:9.6f} {W_3.max():9.6f} {M_d:9.6f} {ratio2:9.6f} {closed:9.6f} "
        f"{B2:9.6f} {cl1:9.6f} {cl2:9.6f} {B2 * M_d:8.5f} {Cd:9.6f} {Cact:9.6f}")
say(f"bounds: 4 sqrt3/(3 pi^2) = {m_univ:.6f} <= m_delta;  M_delta <= 4/(3 pi) = {M_univ:.6f};  (M/m)^2 < 9/8 = 1.125;"
    f"  B^2 < 9/8;  B^2 M <= pi/(3 sqrt3) = {np.pi / (3 * np.sqrt(3)):.6f};  C_delta <= (9/8)^(1/4) = "
    f"{(9 / 8) ** 0.25:.6f}")
say(f"sup term of the sharper constant: (pi/(3 sqrt3))^(1/2) = {np.sqrt(np.pi / (3 * np.sqrt(3))):.6f}")

# ---------------------------------------------------------------------------------------------------------------
say()
say("(5) limits")
d = 1e-4
x3 = np.linspace(-1, 2, 6001)
t3 = (2 * x3 - 1) / 3
W = d / (2 * np.pi) * w_a(d * (x3 - 0.5), d)
W0 = 4 / (3 * np.pi) * np.sqrt(np.maximum(1 - t3 ** 2, 0))
say(f"delta = {d:g}: max over 3I of |W - W_0| = {np.abs(W - W0).max():.2e}  (W_0 = semicircle weight, max 0.4244)")
xI = np.linspace(0, 1, 2001)
tI = (2 * xI - 1) / 3
U = np.array([np.sin((n + 1) * np.arccos(tI)) / np.sqrt(1 - tI ** 2) for n in range(30)])
Phi = phi_formula(range(30), d * (xI - 0.5), d)
phase = np.array([(-1j) ** n for n in range(30)])[:, None]
say(f"delta = {d:g}: max over n < 30 and x in I of |u_n(x) - (-i)^n U_n(t(x))| = {np.abs(Phi - phase * U).max():.2e}")
d = 2 * np.pi / 3 - 1e-6
W = d / (2 * np.pi) * w_a(d * (x3[1:-1] - 0.5), d)
Phi = phi_formula(range(30), d * (xI - 0.5), d)
say(f"delta = 2pi/3 - 1e-6: max over the interior of 3I of |W - 1/3| = {np.abs(W - 1 / 3).max():.2e}; "
    f"max over n < 30, x in I of ||u_n| - 1| = {np.abs(np.abs(Phi) - 1).max():.2e}")
say()
say(f"total time {time.time() - T0:.1f} s")
OUT.close()
