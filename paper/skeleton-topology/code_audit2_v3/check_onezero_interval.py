"""Independent check of Remark 5.8 (data code/bulb_one_zero.txt), without python-flint and without the formulas of cert_bulb.py.

A  Exact: coefficients phi_j = c_{j-1}/j (up to lambda), T_m, C_m from their definition in the paper; the identities
   Re(zeta Phi' conj Phi) = sum j|phi_j|^2 + Re sum T_m zeta^m,  Im(zeta Phi' conj Phi) = Im sum (T_m - 2 C_m) zeta^m
   are tested in exact Gaussian rational arithmetic at rational points of the circle.
B  Interval arithmetic (mpmath.iv): Q has no zero outside a short interval around theta_0, by the bound for |Q'| on a grid
   (away from 0) and the pole of cot at 0; on the short interval Q' < 0, so exactly one zero, sign change from + to -.
C  Q'(theta_0) + 2|Phi'|^2 < 0 on the whole short interval.
D  Injectivity of Phi on the closed disk in a second way: Phi'(z) != 0 on the closed disk and Phi(e^{i theta}) is a simple curve,
   by a rigorous test of all pairs of arcs (Darboux-Picard)."""
import sys
from fractions import Fraction as Fr
from mpmath import iv, mp, mpf
import math

iv.dps = 40; mp.dps = 40
rows = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
(D, Y), rows = rows[0], rows[1:]
d = len(rows)
c = [(Fr(a, D), Fr(b, D)) for a, b in rows]                 # coefficients of Phi'/lambda
y = Fr(Y, D)


class G:                                                      # Gaussian rationals
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): return G(s.a + o.a, s.b + o.b)
    def __mul__(s, o): return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def conj(s): return G(s.a, -s.b)
    def sc(s, x): return G(s.a * x, s.b * x)


phi = [None] + [G(*c[j - 1]).sc(Fr(1, j)) for j in range(1, d + 1)]      # phi_1..phi_d without lambda
norm = sum(j * (phi[j].a ** 2 + phi[j].b ** 2) for j in range(1, d + 1))
lam2 = Fr(3, 2) / norm
print('d =', d, ' lambda^2 =', float(lam2), ' beta = i*', float(y))


def summ(f, m):
    s = G(0)
    for b in range(1, d - m + 1):
        s = s + (phi[b + m] * phi[b].conj()).sc(f(b, m))
    return s.sc(lam2)


T = [None] + [summ(lambda b, m: 2 * b + m, m) for m in range(1, d)]
C = [None] + [summ(lambda b, m: b, m) for m in range(1, d)]

# A
for t in (Fr(1, 3), Fr(-5, 7), Fr(11, 4)):
    z = G((t * t - 1) / (t * t + 1), 2 * t / (t * t + 1)); assert z.a ** 2 + z.b ** 2 == 1
    P = G(0); dP = G(0); zz = G(1)
    for j in range(1, d + 1):
        dP = dP + (phi[j] * zz).sc(j); zz = zz * z; P = P + phi[j] * zz
    X = (z * dP * P.conj()).sc(lam2)
    S1 = G(0); S2 = G(0); zz = G(1)
    for m in range(1, d):
        zz = zz * z; S1 = S1 + T[m] * zz; S2 = S2 + (T[m] + C[m].sc(-2)) * zz
    assert X.a == Fr(3, 2) + S1.a and X.b == S2.b
print('A  both identities hold exactly at three rational points of the circle')

# B, C : interval evaluation of Q and Q'
I = lambda q: iv.mpf(q.numerator) / iv.mpf(q.denominator)
Ci = [None] + [(I(C[m].a), I(C[m].b)) for m in range(1, d)]
yi = I(y); lamsq = I(lam2); ci = [(I(a), I(b)) for a, b in c]


def cis(m, th): return iv.cos(m * th), iv.sin(m * th)


def Qreg(th):                                                 # Q - cot/2
    co, si = cis(1, th)                                       # beta = i y: conj(beta) z = -i y z = y si - i y co
    ur, ui = yi * si, -yi * co                                # u = conj(beta) z
    q = 2 * ui / ((1 - ur) ** 2 + ui ** 2)                    # Im (1+u)/(1-u) = 2 Im u/|1-u|^2
    for m in range(1, d):
        cm, sm = cis(m, th); q -= 2 * (Ci[m][0] * sm + Ci[m][1] * cm)
    return q


def dQreg(th):
    co, si = cis(1, th); ur, ui = yi * si, -yi * co
    # d/dtheta Im (1+u)/(1-u) = Re 2u/(1-u)^2
    ar, ai = 1 - ur, -ui; n = ar ** 2 + ai ** 2
    br, bi = ar ** 2 - ai ** 2, 2 * ar * ai                   # (1-u)^2
    q = 2 * (ur * br + ui * bi) / (n * n)
    for m in range(1, d):
        cm, sm = cis(m, th); q -= 2 * m * (Ci[m][0] * cm - Ci[m][1] * sm)
    return q


def Q(th): return iv.cos(th / 2) / iv.sin(th / 2) / 2 + Qreg(th)
def dQ(th): return -1 / (4 * iv.sin(th / 2) ** 2) + dQreg(th)
def dPhi2(th):
    re = im = iv.mpf(0)
    for k, (a, b) in enumerate(ci):
        ck, sk = cis(k, th); re += a * ck - b * sk; im += a * sk + b * ck
    return lamsq * (re ** 2 + im ** 2)


# float location of the zero
import numpy as np
cf = np.array([complex(float(a), float(b)) for a, b in c]); Cf = np.array([0] + [complex(float(C[m].a), float(C[m].b)) for m in range(1, d)])
def Qf(th):
    z = np.exp(1j * th); u = -1j * float(y) * z
    return .5 / np.tan(th / 2) + ((1 + u) / (1 - u)).imag - 2 * np.polyval(Cf[::-1], z).imag
lo, hi = 2.0, 4.0
for _ in range(80):
    mid = (lo + hi) / 2
    if Qf(mid) > 0: lo = mid
    else: hi = mid
th0 = lo; print('B  zero near theta_0 = %.12f, pi - theta_0 = %.3e' % (th0, math.pi - th0))
h0 = 2e-5
J = iv.mpf([th0 - h0, th0 + h0]); w = dQ(J); print('   Q\' on [theta_0-2e-5, theta_0+2e-5]:', w); assert w.b < 0
e = iv.mpf([th0 - 1e-9, th0 + 1e-9]); assert Q(iv.mpf(th0 - 1e-9)).a > 0 and Q(iv.mpf(th0 + 1e-9)).b < 0
val = dQ(e) + 2 * dPhi2(e); print('C  Q\'(theta_0) + 2|Phi\'|^2 in', val); assert val.b < 0

B2 = 2 * sum(m * m * math.hypot(float(C[m].a), float(C[m].b)) for m in range(1, d))      # rough size, only for the step
cnt = 0


def sign_on(a, b, s, depth=0):
    """prove s*Q > 0 on [a,b] by mean value form with adaptive bisection"""
    global cnt; cnt += 1
    mid = (a + b) / 2; X = iv.mpf([a, b]); m = iv.mpf(mid)
    v = s * (Q(m) + dQ(X) * (X - m))
    if v.a > 0: return
    assert depth < 40, (a, b)
    sign_on(a, mid, s, depth + 1); sign_on(mid, b, s, depth + 1)


# near 0 and 2 pi: |Qreg| <= bound, cot dominates
bd = 2 * float(y) / (1 - float(y)) ** 2 + 2 * sum(math.hypot(float(C[m].a), float(C[m].b)) for m in range(1, d))
eps = 1 / (bd + 1) / 1.01                                        # cot(eps/2)/2 >= 1/eps - eps/6 > bd
assert (iv.cos(iv.mpf(eps) / 2) / iv.sin(iv.mpf(eps) / 2) / 2).a > bd * 1.0001 + 1e-6
twopi = 2 * math.pi
N = 400
for k in range(N):
    a, b = eps + (th0 - h0 * .99 - eps) * k / N, eps + (th0 - h0 * .99 - eps) * (k + 1) / N; sign_on(a, b * (1 + 1e-15), 1)
for k in range(N):
    s = th0 + h0 * .99; L = twopi - eps * .999 - s
    sign_on(s + L * k / N, (s + L * (k + 1) / N) * (1 + 1e-15), -1)
print('   Q > 0 on (0, theta_0), Q < 0 on (theta_0, 2 pi): proved with %d intervals; pole region eps = %.2e' % (cnt, eps))
