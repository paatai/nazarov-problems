"""Hostile audit, phase 2: checks of Theorem 3 that share no code with code_A/.

(1) exact sum_k |c_k| (rational arithmetic on the decimal strings)  -> K subset (sum|c_k|) B.
(2) min rho, max rho and the curvature numerator f = rho^2 + 2 rho'^2 - rho rho'' on [0, pi/2] by a grid of G+1 points plus
    Lipschitz bounds |rho'| <= S1, |f'| <= 2 S0 S1 + 3 S1 S2 + S0 S3, with S_j = sum_k k^j |c_k| (exact rationals).
    Grid values in binary64; a rounding allowance of 1e-9 is subtracted (the float error is < 1e-12 here).
(3) ell_K by a different equation: on L_theta the point u(theta) + s v(theta) (s > 0 clockwise) has modulus sqrt(1+s^2) and
    polar angle theta - arctan(s); the clockwise chord end is the root s_+ > 0 of h(s) = sqrt(1+s^2) - rho(theta - arctan s),
    the counterclockwise one the root s_- of sqrt(1+s^2) - rho(theta + arctan s); ell = s_+ + s_-.  mpmath, 220 digits,
    bisection then Newton.  D(theta) = ell(theta) - ell(theta - pi/2) (the definition, no use of central symmetry).
Usage: python indep_checks.py coeffs.txt n_random [G]
"""
import sys
import random
from fractions import Fraction
import numpy as np
from mpmath import mp, mpf, sqrt, atan, cos, sin, pi, nstr

path = sys.argv[1]
nrand = int(sys.argv[2])
G = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
dec = {}
for line in open(path):
    if line.strip() and not line.startswith("#"):
        k, v = line.split()
        dec[int(k)] = v
assert all(k % 2 == 0 for k in dec), "odd modes present"
Q = {k: Fraction(v) for k, v in dec.items()}
S = [sum(Fraction(k) ** j * abs(c) for k, c in Q.items()) for j in range(4)]
print(f"# {path}: {len(Q)} coefficients, k = {min(Q)}..{max(Q)}")
print(f"(1) sum|c_k| = {float(S[0]):.10f} (exact rational, rounded)   S1 = {float(S[1]):.6f}  S2 = {float(S[2]):.6f}  S3 = {float(S[3]):.6f}")

kk = np.array(sorted(Q))
cf = np.array([float(Q[k]) for k in kk])
phi = np.linspace(0, np.pi / 2, G + 1)
h = (np.pi / 2) / G
CS, SN = np.cos(np.outer(phi, kk)), np.sin(np.outer(phi, kk))
r = CS @ cf
r1 = -(SN * kk) @ cf
r2 = -(CS * kk ** 2) @ cf
f = r * r + 2 * r1 * r1 - r * r2
Lf = 2 * S[0] * S[1] + 3 * S[1] * S[2] + S[0] * S[3]
allow = 1e-9
print(f"(2) grid G={G}: min rho >= {r.min() - float(S[1]) * h / 2 - allow:.7f}, max rho <= {r.max() + float(S[1]) * h / 2 + allow:.7f},"
      f" min f >= {f.min() - float(Lf) * h / 2 - allow:.7f}  (Lipschitz const of f <= {float(Lf):.4f})")
print(f"    rho(0) - rho(pi/2) = {float(sum(c for c in Q.values()) - sum(c * (1 if (k // 2) % 2 == 0 else -1) for k, c in Q.items())):.12f}"
      "  (exact rational)")

mp.dps = 220
C = [(k, mpf(dec[k])) for k in sorted(dec)]


def rho(p):
    z = mp.expj(p)
    zz = z * z
    w = mp.mpc(1)
    out = mpf(0)
    outd = mpf(0)
    kprev = 0
    for k, c in C:
        while kprev < k:
            w *= zz
            kprev += 2
        out += c * w.real
        outd -= k * c * w.imag
    return out, outd


def chord_end(th, side):
    def hval(s):
        p = th - side * atan(s)
        return sqrt(1 + s * s) - rho(p)[0]
    lo, hi = mpf(0), mpf(4)
    assert hval(lo) < 0 and hval(hi) > 0
    for _ in range(40):
        m = (lo + hi) / 2
        if hval(m) < 0:
            lo = m
        else:
            hi = m
    s = (lo + hi) / 2
    for _ in range(30):
        p = th - side * atan(s)
        rv, rd = rho(p)
        hv = sqrt(1 + s * s) - rv
        hd = s / sqrt(1 + s * s) + side * rd / (1 + s * s)
        st = hv / hd
        s -= st
        if abs(st) < mpf(10) ** (-200):
            break
    assert lo <= s <= hi
    return s


def ell(th):
    return chord_end(th, 1) + chord_end(th, -1)


random.seed(20261208)
ths = [mpf(random.random()) * 2 * pi for _ in range(nrand)]
worst = mpf(0)
for th in ths:
    D = ell(th) - ell(th - pi / 2)
    worst = max(worst, abs(D))
print(f"(3) max over {nrand} random theta in [0, 2pi) of |ell_K(theta) - ell_K(theta - pi/2)| = {nstr(worst, 5)}")
th0 = mpf(1) / 3
print(f"    sample: ell_K(1/3) = {nstr(ell(th0), 30)};  ell_K(1/3 + pi) - ell_K(1/3) = {nstr(ell(th0 + pi) - ell(th0), 5)}")
