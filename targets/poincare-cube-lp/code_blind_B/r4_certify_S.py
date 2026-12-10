"""Certified bound sup_{0<u<=1} S(u) <= 0.81, where (R4, bound on C_p for delta <= 0.231)
   S(u) = (1-u)^{1.769} L(1-u) + (2-u) u^{0.769} L(u) - u,   L(x) = log(1/x).
Method: interval arithmetic (mpmath.iv) on a uniform partition of [u0, 1] (S is evaluated on each subinterval as an interval
enclosure, which is rigorous), plus an analytic bound on (0, u0]:
  for u <= u0 = 0.01:  (1-u)^{1.769} L(1-u) <= L(1-u0),  and u^{0.769} L(u) is increasing on (0, e^{-1/0.769}) so
  (2-u) u^{0.769} L(u) <= 2 u0^{0.769} L(u0).  Hence S <= L(0.99) + 2 * 0.01^{0.769} * L(0.01)."""
import mpmath as mp
from mpmath import iv

iv.dps = 30
u0 = mp.mpf("0.01")
small = mp.log(1 / (1 - u0)) + 2 * u0 ** mp.mpf("0.769") * mp.log(1 / u0)
print("analytic bound on (0, 0.01]:", mp.nstr(small, 8))

N = 20000
a, b = iv.mpf("0.01"), iv.mpf(1)
worst = -mp.inf
argw = None
for k in range(N):
    lo = a + (b - a) * k / N
    hi = a + (b - a) * (k + 1) / N
    U = iv.mpf([lo.a, hi.b])
    one_m = 1 - U
    # (1-u)^{1.769} L(1-u): at u = 1 the term is 0 (limit); handle the last cell separately
    if k == N - 1:
        # on [1 - h, 1]: x = 1-u in [0, h], x^{1.769} log(1/x) <= max over [0,h] which is increasing for x < e^{-1/1.769}
        h = (b - a) / N
        t1 = iv.mpf([0, (h.b ** iv.mpf("1.769") * iv.log(1 / h.b)).b])
    else:
        t1 = one_m ** iv.mpf("1.769") * iv.log(1 / one_m)
    t2 = (2 - U) * U ** iv.mpf("0.769") * iv.log(1 / U)
    S = t1 + t2 - U
    if S.b > worst:
        worst, argw = S.b, (lo.a, hi.b)
print("certified sup S on [0.01, 1] <=", mp.nstr(worst, 10), "near u in", [mp.nstr(argw[0], 6), mp.nstr(argw[1], 6)])
print("=> sup S <=", mp.nstr(max(worst, small), 10))
# resulting R4 test: (1 + delta * 0.81) * (1/2) * (2*B1)^delta with B1 <= sqrt(pi/2) + sqrt(2/pi)
B1 = mp.sqrt(mp.pi / 2) + mp.sqrt(2 / mp.pi)
for d in ["0", "0.05", "0.1", "0.15", "0.2", "0.231"]:
    d = mp.mpf(d)
    print(f"delta={mp.nstr(d,4)}: (1+0.81 delta) * 0.5 * (2*B1)^delta = {mp.nstr((1 + mp.mpf('0.81') * d) * mp.mpf('0.5') * (2 * B1) ** d, 8)}")
