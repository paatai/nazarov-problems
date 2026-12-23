"""Hostile audit, item 2/3: independent recomputation of the Lemma X multipliers and of every constant in Theorem A.

(a) |d^l_{q0}(pi/2)|^2 computed independently from scipy's normalized spherical harmonics
    (|Y_l^q(pi/2, 0)|^2 = (2l+1)/(4pi) |d^l_{q0}(pi/2)|^2) and, for small l, from sympy's exact Wigner d,
    compared with the claimed closed form beta_a beta_b.
(b) the bound (l+1)|c_{l,q}|^2 <= (4/pi) sqrt(1+|q|) for l <= 6000 (log-gamma, exact formula).
(c) the SHARP constant of Lemma X for each l: C_l^2 = 4 pi^2 (1+l(l+1))^{1/2} sum_q |c_{l,q}|^2 / (1+|q|)^2
    (attained by w_q parallel), versus the claimed C_X = 4 sqrt(pi (2 zeta(3/2) - 1)).
(d) C_1 (Funk inversion), C_1 C_X, eta at lambda_1 = lambda_2 = 0.1, the closing product, with mpmath (50 digits).
"""
import numpy as np
import mpmath as mp
from math import lgamma, pi, sqrt, log, exp
from scipy.special import sph_harm_y
import sympy as sp
from sympy.physics.quantum.spin import Rotation

mp.mp.dps = 50


def log_beta(j):
    return lgamma(2 * j + 1) - 2 * lgamma(j + 1) - 2 * j * log(2)


def c2_closed(l, q):
    q = abs(q)
    if (l - q) % 2:
        return 0.0
    return exp(log_beta((l - q) // 2) + log_beta((l + q) // 2))


print("(a) closed form vs scipy spherical harmonics (l <= 60) and sympy exact Wigner d (l <= 8)")
err = 0.0
for l in range(0, 61):
    for q in range(0, l + 1):
        Y = sph_harm_y(l, q, np.pi / 2, 0.0)
        d2 = 4 * np.pi / (2 * l + 1) * abs(Y) ** 2
        err = max(err, abs(d2 - c2_closed(l, q)))
print(f"  max |4pi/(2l+1)|Y_l^q(pi/2,0)|^2 - beta_a beta_b| = {err:.2e}")
err2 = 0.0
for l in range(0, 9):
    for q in range(-l, l + 1):
        d = Rotation.d(l, q, 0, sp.pi / 2).doit()
        val = float(sp.nsimplify(sp.simplify(d)) ** 2)
        err2 = max(err2, abs(val - c2_closed(l, q)))
print(f"  max |d^l_q0(pi/2)^2 (sympy exact) - beta_a beta_b| = {err2:.2e}")

print("(b) sup over l <= 6000 of (l+1)|c_{l,q}|^2 / sqrt(1+|q|)  (claimed <= 4/pi = 1.27324)")
worst, arg = 0.0, None
for l in range(0, 6001):
    for q in range(l % 2, l + 1, 2):
        v = (l + 1) * c2_closed(l, q) / sqrt(1 + q)
        if v > worst:
            worst, arg = v, (l, q)
print(f"  max = {worst:.6f} at (l,q) = {arg}")
for q in [10, 100, 1000]:
    best = max((l + 1) * c2_closed(l, q) for l in range(q, 6001, 2))
    print(f"  q={q}: sup_l (l+1)|c|^2 = {best:.4f}, (4/pi)sqrt(1+q) = {4/pi*sqrt(1+q):.4f}, ratio = {best/(4/pi*sqrt(1+q)):.4f}")

print("(c) sharp per-l constant of Lemma X vs claimed C_X")
CX = 4 * mp.sqrt(mp.pi * (2 * mp.zeta(1.5) - 1))
sharp, larg = 0.0, None
for l in list(range(0, 400)) + list(range(400, 6001, 50)):
    s = sum(c2_closed(l, q) * (2 if q else 1) / (1 + q) ** 2 for q in range(l % 2, l + 1, 2))
    Cl = 2 * pi * sqrt(sqrt(1 + l * (l + 1)) * s)
    if Cl > sharp:
        sharp, larg = Cl, l
print(f"  sup_l C_l = {sharp:.4f} at l = {larg};  claimed C_X = {mp.nstr(CX, 12)}")
# large-l behaviour of C_l (should tend to a limit)
for l in [1000, 3000, 6000]:
    s = sum(c2_closed(l, q) * (2 if q else 1) / (1 + q) ** 2 for q in range(l % 2, l + 1, 2))
    print(f"  C_l at l={l}: {2*pi*sqrt(sqrt(1+l*(l+1))*s):.4f}")

print("(d) constants of Theorem A (50-digit arithmetic)")
z32 = mp.zeta(1.5)
print("  zeta(3/2) =", mp.nstr(z32, 20), "  C_X =", mp.nstr(CX, 20), "  C_X^2 = 16 pi (2 zeta(3/2)-1) =", mp.nstr(CX ** 2, 15))
lowbound = 2 * mp.sqrt(2 * mp.pi) * mp.mpf(7) / 9 ** mp.mpf(0.25)
lowbound = 2 * mp.sqrt(2 * mp.pi) * (mp.mpf(7) / 9) ** mp.mpf(0.25)
print("  2 sqrt(2pi) (7/9)^{1/4} =", mp.nstr(lowbound, 15), " -> C_1 <=", mp.nstr(1 / lowbound, 15), "(also k=0: 1/2pi =", mp.nstr(1 / (2 * mp.pi), 8), ")")
C1true = max(1 / (2 * pi * exp(log_beta(k // 2)) * (1 + k * (k + 1)) ** 0.25) for k in range(0, 200001, 2))
print(f"  true C_1 = sup over even k <= 200000: {C1true:.8f}  (limit 1/(2 sqrt(2 pi)) = {1/(2*sqrt(2*pi)):.8f})")
C1 = mp.mpf('0.2125')
eta = mp.mpf('1.5') * mp.mpf('0.01') + 3 * mp.mpf('0.1') + 3 * mp.mpf('0.01') * mp.mpf('0.1')
print("  C_1 C_X with C_1 = 0.2125:", mp.nstr(C1 * CX, 12), "; with C_1 = 1/(2sqrt(2pi)(7/9)^{1/4}):", mp.nstr(CX / lowbound, 12))
print("  eta(0.1, 0.1) =", mp.nstr(eta, 10), "; C_1 C_X eta =", mp.nstr(C1 * CX * eta, 12), "; with sharp C_1:", mp.nstr(CX / lowbound * eta, 12))
print("  with true C_1 (0.1995):", f"{C1true * float(CX) * float(eta):.6f}", "; with sharp per-l Lemma X constant:", f"{C1true * sharp * float(eta):.6f}")
# largest lambda (=lambda_1=lambda_2) for which the proof closes with the proved constants
f = lambda lam: C1 * CX * (mp.mpf('1.5') * lam ** 2 + 3 * lam + 3 * lam ** 3) - 1
print("  largest common lambda with C_1 C_X eta < 1 (proved constants):", mp.nstr(mp.findroot(f, 0.1), 8))
# s > 3/4 generalization: sum (1+|q|)^{1/2-2s}
for s in [0.76, 0.8, 1.0]:
    print(f"  s={s}: sum_q (1+|q|)^(1/2-2s) = {mp.nstr(2*mp.zeta(2*s-0.5)-1, 8)}")
