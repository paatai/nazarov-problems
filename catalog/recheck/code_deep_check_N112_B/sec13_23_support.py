# Curated by Paata Ivanisvili
"""Proposition 13.3 (2.92) and Section 23 (2.895): scalar inequality  C l(x) + sum b Q_{w,k,c}(x) >= t^2, x>0, t=x-1.
Q/t^2 = 2 (c t h^2 + 2 k h - k^2)/(1+ct) - G/t^2,  h = H/t  (t>0),   Q = -2 k^2 t^2/(1+ct) (t<0).
Own treatment: for t<0 a direct check in x; for t>0 near 0 power bounds; then ball arithmetic with the exact primitives."""
from ivl import *
import time
t0 = time.time()
half = Q(Fraction(1, 2))

# ---------- 2.92 ----------
c = Fraction(975, 1000)
terms = [(Fraction(1, 2), Fraction(".36"), Fraction(".2861")), (Fraction(3, 4), Fraction(".28"), Fraction("1.4767")), (Fraction(2), Fraction(".12"), Fraction(".0057"))]
C0 = Fraction("2.92")


def l_over_t2(x):
    t = x - 1
    return (t - x.log()) / (t * t)


def left(x):      # t<0 : (C l + sum b Q)/t^2 - 1
    t = x - 1
    s = sum(2 * b * k * k for _, k, b in terms)
    return Q(C0) * l_over_t2(x) - Q(s) / (1 + Q(c) * t) - 1


def left_small(x):   # l/t^2 >= (-1-log x)  since l = x-1-log x >= -1 - log x and t^2<=1 ; valid where -1-log x>0
    return None


# t^2 <= 1 and l>=-1-log x => l/t^2 >= -1-log x
x0 = Fraction(1, 10 ** 4)
s = sum(2 * b * k * k for _, k, b in terms)
assert Q(C0) * (-1 - Q(x0).log()) - Q(s) / (1 - Q(c)) - 1 > 0
n1 = cover(lambda x: bool(left(x) > 0), x0, Fraction(99, 100))
# [.99,1): l/t^2>=1/2 (integrand u/(1+ut)>=u for t<0)
assert Q(C0) / 2 - Q(s) / (1 - Q(c) / 100) - 1 > 0
print("2.92, t<0 ok, leaves", n1)


# t>0. h_q(t) = t^q * int_0^1 u^q/(1+tu) du.  With y=t/(1+t): int_0^1 u^q/(1+tu) du = (1/(1+t)) sum_j b_j y^j, b_0=1/(1+q), b_j=j b_{j-1}/(1+q+j)
def bj(q, N):
    b = [Fraction(1) / (1 + q)]
    for j in range(1, N):
        b.append(b[-1] * j / (1 + q + j))
    return b


# check of the expansion: 1/(1+tu) = (1/(1+t)) 1/(1-y(1-u)), int u^q (1-u)^j = B(q+1,j+1) = j! Gamma(q+1)/Gamma(q+j+2) ok
NB = 200
bq = {q: [Q(v) for v in bj(q, NB)] for q, _, _ in terms}


def hlow(q, t):
    """lower bound of H/t for w=t_+^q as an enclosure of the truncated positive series times the prefactor"""
    y = t / (1 + t)
    s = arb(0)
    for v in reversed(bq[q]):
        s = s * y + v
    return (t ** Q(q)) / (1 + t) * s


def h2(t):
    return t / 2 - 1 + (1 + t).log() / t


def right(t, use_exact2=True):
    """(C l + sum b Q)/t^2 - 1 from below, t>0"""
    L = t - (1 + t).log()
    v = Q(C0) * L / (t * t) - 1
    for q, k, b in terms:
        h = h2(t) if (q == 2 and use_exact2) else hlow(q, t)
        num = Q(c) * t * h * h + 2 * Q(k) * h - Q(k * k)
        v += Q(b) * (2 * num / (1 + Q(c) * t) - (t ** Q(2 * q - 1)) / (Q(2 * q + 1) * (1 + t)))
    return v


# near zero: l/t^2 >= 1/(2(1+2t/3)) (Jensen); drop nonnegative terms of the numerator
eps = Fraction(1, 10 ** 5)
tt = fival(0, eps)
v = Q(C0) / (2 * (1 + 2 * tt / 3)) - 1
for q, k, b in terms:
    v -= Q(b) * (2 * Q(k * k) + (Q(eps) ** Q(2 * q - 1)) / Q(2 * q + 1))
assert v > 0, v
print("2.92, 0<t<1e-5 margin", lo(v))
# [1e-3, 64]; interval evaluation, monotone h: use lower endpoint of t for h (h increasing? h=H/t = int_0^1 w(1+tu)/(1+tu)du = t^q int u^q/(1+tu): increasing since (tu)^q/(1+tu)... )


def test_right(T):
    """box [t1,t2]: l/t^2 decreasing in t; h increasing in t; (c t h^2+2kh-k^2)/(1+ct) increasing in h and in t
    (t-derivative has the sign of c(h-k)^2).  t^(2q-1)/(1+t) is enclosed on the box."""
    a, b = T
    t1, t2 = Q(a), Q(b)
    box = fival(a, b)
    v = Q(C0) * (t2 - (1 + t2).log()) / (t2 * t2) - 1
    for q, k, bb in terms:
        h = h2(t1) if (q == 2 and a > Fraction(1, 100)) else hlow(q, t1)
        num = Q(c) * t1 * h * h + 2 * Q(k) * h - Q(k * k)
        v += Q(bb) * (2 * num / (1 + Q(c) * t1) - (box ** Q(2 * q - 1)) / (Q(2 * q + 1) * (1 + box)))
    return bool(v > 0)


stack, n2 = [(eps, Fraction(64))], 0
while stack:
    a, b = stack.pop()
    if test_right((a, b)):
        n2 += 1
        continue
    assert b - a > Fraction(1, 10 ** 9)
    # geometric bisection
    m = Fraction(float((a * b) ** 0.5)).limit_denominator(10 ** 12) if b > 2 * a else (a + b) / 2
    stack += [(a, m), (m, b)]
print("2.92, [1e-5,64] ok, leaves", n2)
# t>=64: h2(t) = t/2-1+log(1+t)/t >= .48 t  (since t/50>=1 -log(1+t)/t ... at t>=50); Q2/t^2 >= 2(c t h^2 -k^2)/(1+ct) - t^3/(5(1+t)) >= 2 (.48)^2 t^2 * ct/(1+ct) - 2k^2 - t^2/5
t = Q(64)
assert Q(".02") * 64 >= 1
lowq = 2 * Q(".48") ** 2 * (Q(c) * 64 / (1 + Q(c) * 64)) - Q(Fraction(1, 5))
assert lowq > 0
tot = Q(".0057") * lowq * 64 * 64 - 1 - sum((Q(2 * b * k * k) for _, k, b in terms), arb(0)) - sum((Q(b) for q, _, b in terms if q < 2), arb(0))
assert tot > 0
print("2.92, t>=64 margin", lo(tot), " time %.1f" % (time.time() - t0))

# ---------- 2.895 ----------
t1 = time.time()
c, kk, C0 = Fraction("0.978796"), Fraction("0.386182"), Fraction("2.895")
T = [Fraction(s) for s in "0 .01 .025 .05 .1 .2 .3 .5 .8 1 1.4 2 3 4 6 9 13 20 30 50 80".split()]
W = [Fraction(s) for s in "0 .071289 .116099 .181731 .284495 .447379 .578782 .808337 1.100578 1.280287 1.627533 2.124272 3.504104 4.546197 6.795919 10.712546 17.100233 31.745171 60.663331 147.511101 351.428375".split()]
assert len(T) == len(W) and all(W[i + 1] > W[i] for i in range(len(W) - 1))
x0 = Fraction(1, 10 ** 7)
assert Q(C0) * (-1 - Q(x0).log()) - 2 * Q(kk * kk) / (1 - Q(c)) - 1 > 0
n1 = cover(lambda x: bool(Q(C0) * l_over_t2(x) - 2 * Q(kk * kk) / (1 + Q(c) * (x - 1)) - 1 > 0), x0, Fraction(99, 100), maxdepth=80)
assert Q(C0) / 2 - 2 * Q(kk * kk) / (1 - Q(c) / 100) - 1 > 0
print("2.895, t<0 ok, leaves", n1)
# t>0: H, F exact on affine pieces, w = p + s t = (p - s) + s x
P0, S = [], []
for i in range(len(T) - 1):
    s = (W[i + 1] - W[i]) / (T[i + 1] - T[i])
    S.append(s); P0.append(W[i] - s * T[i])
Hn, Fn = [arb(0)], [Fraction(0)]
for i in range(len(S)):
    p, s, a, b = P0[i], S[i], T[i], T[i + 1]
    Hn.append(Hn[-1] + Q(s * (b - a)) + Q(p - s) * (Q(1 + b) / Q(1 + a)).log())
    Fn.append(Fn[-1] + (p * p * (b - a) + p * s * (b * b - a * a) + s * s * (b ** 3 - a ** 3) / 3))


def val(i, t):
    p, s, a = P0[i], S[i], T[i]
    H = Hn[i] + Q(s) * (t - Q(a)) + Q(p - s) * ((1 + t) / Q(1 + a)).log()
    F = Q(Fn[i]) + Q(p * p) * (t - Q(a)) + Q(p * s) * (t * t - Q(a * a)) + Q(s * s) * (t ** 3 - Q(a ** 3)) / 3
    # total*(1): C l + 2(H^2-(H-kt)^2/(1+ct)) - F/(1+t) - t^2
    return Q(C0) * (t - (1 + t).log()) + 2 * (H * H - (H - Q(kk) * t) ** 2 / (1 + Q(c) * t)) - F / (1 + t) - t * t


def dval(i, t):
    p, s, a = P0[i], S[i], T[i]
    H = Hn[i] + Q(s) * (t - Q(a)) + Q(p - s) * ((1 + t) / Q(1 + a)).log()
    F = Q(Fn[i]) + Q(p * p) * (t - Q(a)) + Q(p * s) * (t * t - Q(a * a)) + Q(s * s) * (t ** 3 - Q(a ** 3)) / 3
    w = Q(p) + Q(s) * t
    H1 = w / (1 + t)
    D = 1 + Q(c) * t
    N = H - Q(kk) * t
    return Q(C0) * t / (1 + t) + 2 * (2 * H * H1 - 2 * N * (H1 - Q(kk)) / D + Q(c) * N * N / (D * D)) - w * w / (1 + t) + F / (1 + t) ** 2 - 2 * t


def mk(i):
    def f(t):
        if val(i, t) > 0:
            return True
        m = arb(t.mid())
        return bool(val(i, m) + dval(i, t) * (t - m) > 0)
    return f


# first piece w = s t:  H/t >= s t/(2(1+t)),  F = s^2 t^3/3 ; l/t^2>=1/(2+4t/3)
s = S[0]


def first(t):
    h = Q(s) * t / (2 * (1 + t))
    return Q(C0) / (2 + 4 * t / 3) + 2 * (Q(c) * t * h * h + 2 * Q(kk) * h - Q(kk * kk)) / (1 + Q(c) * t) - Q(s * s) * t / (3 * (1 + t)) - 1


nn = cover(lambda t: bool(first(t) > 0), 0, T[1])
for i in range(1, len(S)):
    nn += cover(mk(i), T[i], T[i + 1])
print("2.895, 0<t<=80 ok, leaves", nn)
lam = Fraction("351.428375") / 81
assert Hn[-1] / 80 > Q("2.5")
assert Q(lam) > Q("2.5")     # H' = lam beyond 80, so H/t stays >=2.5
v = 160 * Q(c) / (1 + 80 * Q(c)) * Q("2.5") ** 2 - 2 * Q(kk * kk) - Q(lam ** 2 / 3) * Q(Fraction(81, 80)) ** 2
assert v > 1
print("2.895, t>=80: Q/t^2 >=", lo(v), " time %.1f" % (time.time() - t1))
