# Curated by Paata Ivanisvili
"""Floating point sanity checks (18 digits, not part of the proof) of the identities used in constructor_A.md:
 1. density formula and psi = double integral;  2. derivatives of psi;  3. decomposition of the four-point difference (cases I and II);
 4. inequalities (A'), (B'), (FI) and the four-point lemma on random quadruples;  5. curvature formula on the arcs."""
from mpmath import mp, mpf, sqrt, exp, log, erfc, pi, quad
import random
mp.dps = 18
random.seed(5)
s3 = sqrt(3)
phi = lambda x: exp(-x * x / 2)
Phi = lambda x: sqrt(pi / 2) * erfc(x / sqrt(2))
M = lambda a, b: (a + b) / sqrt(4 + (b - a) ** 2)
def R(a, b):
    h = (b - a) / 2; d = 1 + h * h
    return log(1 - a * h) - mpf(3) / 2 * log(d) + (b * b - M(a, b) ** 2) / 2
def P(a, b):
    h = (b - a) / 2; d = 1 + h * h
    return log(1 + b * h) - mpf(3) / 2 * log(d) + (a * a - M(a, b) ** 2) / 2
psi = lambda a, b: (Phi(a) + Phi(b)) / 2 - Phi(M(a, b))
def omt(a, b):
    h = (b - a) / 2; mu = (a + b) / 2; d = 1 + h * h
    return phi(M(a, b)) * h * h * mu * (3 - mu * mu + 3 * h * h) / (4 * d ** mpf('3.5')) / (phi(a) * phi(b))
nu = lambda x: -Phi(x)
e1 = e2 = e3 = 0; ma = mb = mf = m1 = m2 = 1e9
for it in range(4):
    y = sorted(mpf(random.uniform(1, float(s3))) for _ in range(4)); y1, y2, y3, y4 = y
    dbl = quad(lambda q: quad(lambda p: omt(p, q) * phi(p), [y1, q]) * phi(q), [y1, y4])
    e1 = max(e1, abs(dbl - psi(y1, y4)))
    N, Np = M(y1, y2), M(y3, y4); M14, M23 = M(y1, y4), M(y2, y3)
    D = Phi(M(N, Np)) - Phi(M(M14, M23))
    a = lambda q: (exp(R(y1, q)) - 2 * exp(R(N, q)) + exp(R(y2, q))) / 4
    j = lambda q: (exp(R(N, q)) - exp(R(y2, q))) / 2
    B = quad(lambda p: (2 * exp(P(p, Np)) - exp(P(p, y3)) - exp(P(p, y4))) / 4 * phi(p), [y2, y3])
    I = quad(lambda q: a(q) * phi(q), [y2, y3, y4]) + quad(lambda q: j(q) * phi(q), [Np, y4]) + B - psi(N, y2) - psi(y3, Np) + psi(M14, M23)
    b = lambda p: (2 * exp(P(p, Np)) - exp(P(p, y3)) - exp(P(p, y4))) / 4
    jp = lambda p: (exp(P(p, y3)) - exp(P(p, Np))) / 2
    A = quad(lambda q: a(q) * phi(q), [y2, y3])
    II = quad(lambda p: b(p) * phi(p), [y1, y2, y3]) + quad(lambda p: jp(p) * phi(p), [y1, N]) + A - psi(N, y2) - psi(y3, Np) + psi(M14, M23)
    e2 = max(e2, abs(I - D)); e3 = max(e3, abs(II - D))
print("psi = double integral of the density: max error %s" % mp.nstr(e1, 3))
print("four-point decomposition, case I: %s, case II: %s" % (mp.nstr(e2, 3), mp.nstr(e3, 3)))
for it in range(1500):
    y1, y2, y3, y4 = sorted(mpf(random.uniform(1, float(s3))) for _ in range(4))
    if min(y2 - y1, y3 - y2, y4 - y3) < 1e-3: continue
    N = M(y1, y2); q = y3
    ma = min(ma, (exp(R(y1, q)) - 2 * exp(R(N, q)) + exp(R(y2, q))) / ((1 - exp(P(N, y2))) * exp(R(y1, q))))
    Np = M(y3, y4)
    mb = min(mb, (2 * exp(P(y1, Np)) - exp(P(y1, y3)) - exp(P(y1, y4))) / (exp(R(y3, Np)) - 1))
    r = R(M(y1, y3), M(y2, y4)) - P(M(y1, y4), M(y2, y3))
    if r > 0: mf = min(mf, (R(y1, y4) - R(y2, y4)) / r)
    T = M(M(y1, y4), M(y2, y3))
    m1 = min(m1, T - M(M(y1, y2), M(y3, y4))); m2 = min(m2, T - M(M(y1, y3), M(y2, y4)))
print("min ratios (A') %s (B') %s (FI) %s; min of nested minus other pairings: %s, %s" % tuple(mp.nstr(v, 4) for v in (ma, mb, mf, m1, m2)))
# curvature formula on I_{3/2}
import arcs
from fractions import Fraction as Fr
T = arcs.Tree(2); T.refine(Fr(1), Fr(2), 1, 16)
A, B, C = T.arcs[Fr(1)], T.arcs[Fr(2)], T.arcs[Fr(3, 2)]
from flint import arb
x = ((C.q + C.r) / 2).mid()
s, a, b, L, v = arcs.solve_pair(A, B, x, arcs.s_from_a(x, A.r))
from zonelib import derivs, init, S3
import zonelib
TT = arb(1); ta = zonelib.S3 - a; tb = zonelib.S3 - b
Ra, Rb, Pa, Pb, al, be = derivs(TT, ta, tb)
ka, kb = A.kap(a), B.kap(b); ga = Ra - Pa; gb = Rb - Pb
k = ((kb - Rb) * (ka + ga) - Ra * (kb - gb)) / (al * (kb - gb) + be * (ka + ga))
print("curvature of L on I_{3/2}: formula %s, polynomial %s" % (k.str(10, radius=False), C.kap(x).str(10, radius=False)))
