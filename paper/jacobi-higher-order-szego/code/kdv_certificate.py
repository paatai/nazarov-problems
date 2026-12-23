# Curated by Paata Ivanisvili
"""Exact check of the positivity used in the proof of Lemma 4.3 (rational arithmetic only).

G(t) = (1-t^2) S(t), S(t) = (-11 + 18 t + 19 t^2 - 5 t^3)/10.  At the point (t, 1-t^2):
   (3+t^2) gamma_p = 7 G - 2 t G',   gamma_u = G' + 2 t gamma_p,
   f_0 = (5/4) t^4 - 5 t (1-t^2)^2 + (1-t^2) gamma_u - gamma_p^2/4.
The program computes R = 400 (3+t^2)^2 f_0, compares it with the polynomial (4.3) of the paper and
shows that all Bernstein coefficients of degree 10 of R on [-1,0] and on [0,1] are positive.
Since the Bernstein polynomials are non-negative and have the sum 1, R is at least the smallest coefficient.
"""
from fractions import Fraction as F
from math import comb


def add(a, b, s=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0)) + s * (b[i] if i < len(b) else F(0)) for i in range(n)]


def mul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def der(a):
    return [i * a[i] for i in range(1, len(a))]


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a


t = [F(0), F(1)]
one_t2 = [F(1), F(0), F(-1)]            # 1 - t^2
D = [F(3), F(0), F(1)]                  # 3 + t^2
S = [F(-11, 10), F(18, 10), F(19, 10), F(-5, 10)]
G = mul(one_t2, S)
dG = der(G)
N = add([7 * c for c in G], mul([F(0), F(2)], dG), -1)          # N = D * gamma_p

# D^2 f_0 = D^2 ( (5/4) t^4 - 5 t (1-t^2)^2 + (1-t^2) G' ) + 2 t (1-t^2) D N - N^2/4
base = add([F(0)] * 4 + [F(5, 4)], mul([F(0), F(-5)], mul(one_t2, one_t2)))
base = add(base, mul(one_t2, dG))
R = mul(mul(D, D), base)
R = add(R, mul(mul(mul([F(0), F(2)], one_t2), D), N))
R = add(R, [F(1, 4) * c for c in mul(N, N)], -1)
R = trim([400 * c for c in R])

paper = [551, -1020, 360, 3618, -2774, -4150, 4711, -1866, 1449, 90, -25]     # coefficients of 1, t, ..., t^10
assert R == [F(c) for c in paper], R


def bernstein(P, a, b):
    """Bernstein coefficients of P on [a,b], degree = deg P"""
    n = len(P) - 1
    Q = [F(0)] * (n + 1)                # P(a + (b-a) x)
    pw = [F(1)]
    for c in P:
        for i, y in enumerate(pw):
            Q[i] += c * y
        pw = mul(pw, [F(a), F(b - a)])
    return [sum(F(comb(j, i), comb(n, i)) * Q[i] for i in range(j + 1)) for j in range(n + 1)]


for a, b in ((-1, 0), (0, 1)):
    B = bernstein(R, a, b)
    assert min(B) > 298
    print("[%d,%d]: smallest Bernstein coefficient %s = %.4f" % (a, b, min(B), float(min(B))))
print("R > 0 on [-1,1]: proved")
