# Curated by Paata Ivanisvili
"""Exact proof (integers and rationals only) that (1D_4) is false: d = 4, D = 6, m = 2.
R(f) = E f^3 Lf / E f^4.
(A) radial f = L_2(s) + a L_3(s) on R^2, s = r^2/2 (exponential, mean 1; L = 2n on L_n(s)): R(f) = q2 for a rational a.
(B) for every g = u He_4 + v He_5 + w He_6 on R, not 0: E g^3 Lg > q1 E g^4 with a rational q1 > q2."""
from fractions import Fraction as Fr
from math import factorial, comb
import sys

# ---------- polynomials in one variable: lists of coefficients
def mul(a, b):
    c = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def lin(*t):
    n = max(len(a) for _, a in t); c = [Fr(0)] * n
    for k, a in t:
        for i, x in enumerate(a): c[i] += Fr(k) * x
    return c
expm = lambda a: sum(x * factorial(i) for i, x in enumerate(a))                 # E under exp(-s) ds
def gm(n):
    r = 1
    for k in range(1, n, 2): r *= k
    return 0 if n % 2 else r
gau = lambda a: sum(x * gm(i) for i, x in enumerate(a))
Lag = lambda n: [Fr((-1) ** k * comb(n, k), factorial(k)) for k in range(n + 1)]
def He(n):
    a, b = [Fr(1)], [Fr(0), Fr(1)]
    if n == 0: return a
    for k in range(1, n): a, b = b, lin((1, mul([Fr(0), Fr(1)], b)), (-k, a))
    return b

# ---------- (A)
def q_rad(a):
    f = lin((1, Lag(2)), (a, Lag(3))); Lf = lin((4, Lag(2)), (6 * a, Lag(3))); f3 = mul(f, mul(f, f))
    return expm(mul(f3, Lf)) / expm(mul(f3, f))
a = Fr(-1, 4)
for k in range(1, 200):                                                         # choose a good simple rational a
    c = Fr(k, 200)
    for sg in (1, -1):
        if q_rad(sg * c) < q_rad(a): a = sg * c
q2 = q_rad(a); print('(A) a =', a, '  R(f) = q2 =', q2, '=', float(q2))

# ---------- (B) quartic form in (u, v, w), computed exactly
H = {0: He(4), 1: He(5), 2: He(6)}; lev = {0: 4, 1: 5, 2: 6}
from itertools import product
T = {}
def E4(i, j, k, l):
    key = tuple(sorted((i, j, k, l)))
    if key not in T: T[key] = gau(mul(mul(H[key[0]], H[key[1]]), mul(H[key[2]], H[key[3]])))
    return T[key]
def form(q1):
    F = {}
    for i, j, k, l in product(range(3), repeat=4):
        e = [0, 0, 0]
        for z in (i, j, k, l): e[z] += 1
        F[tuple(e)] = F.get(tuple(e), 0) + (lev[l] - q1) * E4(i, j, k, l)
    return F
# Sturm: number of real roots of a polynomial with rational coefficients
def deg(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def rem(a, b):
    a = deg(a); b = deg(b)
    while len(a) >= len(b):
        k = a[-1] / b[-1]; s = len(a) - len(b)
        a = deg([x - (k * b[i - s] if i >= s else 0) for i, x in enumerate(a)][:-1])
        if not a: break
    return a
def real_roots(p):
    p = deg(p); ch = [p, deg([i * x for i, x in enumerate(p)][1:])]
    while len(ch[-1]) > 1:
        r = rem(ch[-2], ch[-1])
        if not r: break
        ch.append([-x for x in r])
    def changes(sg):
        v = [c[-1] * sg ** (len(c) - 1) for c in ch]
        return sum(1 for x, y in zip(v, v[1:]) if x * y < 0)
    return changes(-1) - changes(1)
q1 = Fr(341, 100)
F = form(q1)
assert all(c == 0 for e, c in F.items() if e[1] % 2)                            # even in v
A = [F.get((4 - j, 0, j), Fr(0)) for j in range(5)]                             # A(u,w) = sum A_j u^{4-j} w^j
B = [F.get((2 - j, 2, j), Fr(0)) for j in range(3)]                             # coefficient of v^2
C = F[(0, 4, 0)]
print('(B) q1 =', q1, '=', float(q1))
print('    A(1,w) coefficients:', [str(x) for x in A], ' real roots:', real_roots(A), ' A(1,0) > 0:', A[0] > 0, ' A(0,1) > 0:', A[4] > 0)
print('    B(1,w) coefficients:', [str(x) for x in B], ' discriminant < 0:', B[1] ** 2 - 4 * B[0] * B[2] < 0, ' B(1,0) > 0:', B[0] > 0)
print('    C =', C, '> 0:', C > 0)
okB = real_roots(A) == 0 and A[0] > 0 and A[4] > 0 and B[1] ** 2 - 4 * B[0] * B[2] < 0 and B[0] > 0 and C > 0
print('    so E g^3 Lg - q1 E g^4 = A(u,w) + v^2 B(u,w) + C v^4 > 0 for (u,v,w) != 0:', okB)
print('q2 < q1:', q2 < q1, '  ==> (1D_4) is false:', okB and q2 < q1)

# ---------- (C) t -> infinity: K_m = sup |Pi_d f|_4 / |f|_4 over P_[d,D](R^m), d = 4, D = 6.  By convexity and parity the sup on the line is 1/min_b |He_4 + b He_6|_4 * |He_4|_4.
print('(C) t -> infinity, d = 4, D = 6, p = 4')
P2 = [Fr(2), Fr(-4), Fr(1)]; P3 = [Fr(-6), Fr(18), Fr(-9), Fr(1)]                # monic Laguerre polynomials, alpha = 0
def quart(A, B, m):
    out = []
    for j in range(5):
        x = [Fr(1)]
        for _ in range(4 - j): x = mul(x, A)
        for _ in range(j): x = mul(x, B)
        out.append(m(x))
    return out
M = quart(P2, P3, expm); G = quart(He(4), He(6), gau)
print('    E P_2^{4-j} P_3^j , j = 0..4, s exponential:', [str(x) for x in M])
print('    E He_4^{4-j} He_6^j, j = 0..4, standard Gaussian:', [str(x) for x in G])
ev = lambda c, z: sum(comb(4, j) * x * z ** j for j, x in enumerate(c)) / c[0]
a = Fr(-3, 25)
print('    radial: E(P_2 + a P_3)^4 / E P_2^4 at a =', a, ':', ev(M, a), '=', float(ev(M, a)))
k = Fr(142, 1000)
pol = [comb(4, j) * x / G[0] for j, x in enumerate(G)]; pol[0] -= k
print('    line: E(He_4 + b He_6)^4 / E He_4^4 -', k, 'has', real_roots(pol), 'real roots, value at b = 0:', pol[0], '> 0')
print('    so K_2 > K_1:', ev(M, a) < k and real_roots(pol) == 0, '  ==> the two suprema in (1D_4) differ for all large t')
