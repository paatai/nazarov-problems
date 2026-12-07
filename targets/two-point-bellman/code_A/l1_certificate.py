"""Interval-arithmetic certificate for TP4' (constructor A, two-point-bellman):
an explicit finite dyadic martingale g with E g = 0 and E|g| > sqrt(pi/2) E S(g).

Construction (all quantities are continuous functions of theta = r_1):
  r_0 = 0, r_1 = theta;  a_0 = r_1/sqrt(1-r_1^2);  for i >= 1:
  a_i = (r_i^2 - r_{i-1}^2) / (r_i + r_{i-1} sqrt(1 + r_i^2 - r_{i-1}^2))   [root of (r_i-a)^2 = r_{i-1}^2 (1+a^2)]
  r_{i+1} = (r_i + a_i)/sqrt(1+a_i^2).
  If 0 <= r_{i-1} and a_i <= r_i then (r_i - a_i)/sqrt(1+a_i^2) = r_{i-1} exactly.
  theta is the root of r_4(theta) = 1 (bracketed rigorously below; IVT).
Martingale: g_0 = 0, first increment +-1 (state (x,S) = (+-1,1), ratio r_4 = 1).  In ratio state r_i the next increment
is +-a_i S (fair coin), which moves the ratio x/S to r_{i+-1} (r_0 = 0 goes to +-r_1; the negative side is the mirror
image).  Stop on reaching r_6 or after T = 1000 further steps.  Then
  E|g|   = A_T(4),  A_t(i) = c_i/2 (A_{t-1}(i-1) + A_{t-1}(i+1)),  A_0(i) = r_i,  A_t(6) = r_6,  A_t(0) = c_0 A_{t-1}(1),
  E S(g) = B_T(4),  same recursion with B_0 = 1, B_t(6) = 1,          where c_i = sqrt(1 + a_i^2).
"""
import mpmath as mp
from mpmath import iv

K, M, T = 4, 6, 1000
mp.mp.dps = 50
iv.dps = 50


def chain(ctx, theta):
    r = [ctx.mpf(0), theta]
    a = [theta / ctx.sqrt(1 - theta ** 2), theta]
    while len(r) <= M:
        i = len(r) - 1
        if i >= 2:
            a.append((r[i] ** 2 - r[i - 1] ** 2) / (r[i] + r[i - 1] * ctx.sqrt(1 + r[i] ** 2 - r[i - 1] ** 2)))
        r.append((r[i] + a[i]) / ctx.sqrt(1 + a[i] ** 2))
    return r, a[:M]


# 1. locate theta in multiprecision, then bracket it rigorously
lo, hi = mp.mpf("0.2"), mp.mpf("0.4")
for _ in range(150):
    mid = (lo + hi) / 2
    if chain(mp, mid)[0][K] > 1:
        hi = mid
    else:
        lo = mid
th_lo, th_hi = lo - mp.mpf("1e-40"), hi + mp.mpf("1e-40")
r4_lo = chain(iv, iv.mpf(th_lo))[0][K]
r4_hi = chain(iv, iv.mpf(th_hi))[0][K]
assert r4_lo.b < 1 < r4_hi.a, (r4_lo, r4_hi)
print(f"theta in [{mp.nstr(th_lo, 30)}, {mp.nstr(th_hi, 30)}]; r_4(lo) < 1 < r_4(hi) certified")

# 2. interval enclosure of the chain over the whole bracket
theta = iv.mpf([th_lo, th_hi])
r, a = chain(iv, theta)
for i in range(2, M):  # i = 1: a_1 = r_1, down-child exactly r_0 = 0
    assert r[i - 1].a >= 0 and (r[i] - a[i]).a > 0, i  # validity of the exact down-child relation
for i in range(M):
    assert (r[i + 1] - r[i]).a > 0
assert abs(r[K] - 1).b < mp.mpf("1e-30")
c = [iv.sqrt(1 + x ** 2) for x in a]

# 3. E|g| and E S(g) by the backward recursion, in interval arithmetic
A = [x for x in r]
B = [iv.mpf(1)] * (M + 1)
for _ in range(T):
    A2, B2 = A[:], B[:]
    A2[0], B2[0] = c[0] * A[1], c[0] * B[1]
    for i in range(1, M):
        A2[i] = c[i] / 2 * (A[i - 1] + A[i + 1])
        B2[i] = c[i] / 2 * (B[i - 1] + B[i + 1])
    A2[M], B2[M] = r[M], iv.mpf(1)
    A, B = A2, B2
EA, EB = A[K], B[K]
ratio = EA / EB
target = iv.sqrt(iv.pi / 2)
print("r_i in", [mp.nstr(x.mid, 15) for x in r], " max width", mp.nstr(max(x.delta for x in r), 3))
print("a_i in", [mp.nstr(x.mid, 15) for x in a])
print(f"E|g|   in [{mp.nstr(EA.a, 20)}, {mp.nstr(EA.b, 20)}]")
print(f"E S(g) in [{mp.nstr(EB.a, 20)}, {mp.nstr(EB.b, 20)}]")
print(f"ratio  in [{mp.nstr(ratio.a, 20)}, {mp.nstr(ratio.b, 20)}]")
print(f"sqrt(pi/2) <= {mp.nstr(target.b, 20)}")
assert ratio.a > target.b
print(f"CERTIFIED: E|g| / E S(g) > sqrt(pi/2); hence a two-point (even dyadic) certificate gives at most "
      f"c_1 <= {mp.nstr(1 / ratio.a, 10)} < sqrt(2/pi) = {mp.nstr(mp.sqrt(2 / mp.pi), 10)}")
