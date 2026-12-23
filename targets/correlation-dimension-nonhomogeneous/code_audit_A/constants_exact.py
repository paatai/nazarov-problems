# Curated by Paata Ivanisvili
# Independent re-computation of the constants in Theorems 1, 2, 3, 3'.
# Own interval arithmetic: intervals with rational end points, outward rounding to 10^-40,
# log and exp by Taylor series with explicit remainder bounds.  No floating point is used.
from fractions import Fraction as F

DEN = 10 ** 40


def dn(x): return F((x.numerator * DEN) // x.denominator, DEN)
def up(x): return F(-((-x.numerator * DEN) // x.denominator), DEN)


class I:
    def __init__(s, a, b=None):
        s.a = F(a); s.b = F(a if b is None else b)
        assert s.a <= s.b
    @staticmethod
    def r(a, b): return I(dn(a), up(b))
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I.r(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return I(-s.b, -s.a)
    def __sub__(s, o): return s + (-(o if isinstance(o, I) else I(o)))
    def __rsub__(s, o): return I(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        v = [s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b]; return I.r(min(v), max(v))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, I) else I(o); assert o.a > 0 or o.b < 0
        return s * I.r(1 / o.b, 1 / o.a)
    def __rtruediv__(s, o): return I(o) / s
    def lt(s, o): return s.b < (o.a if isinstance(o, I) else F(o))
    def gt(s, o): return s.a > (o.b if isinstance(o, I) else F(o))
    def __repr__(s): return "[%.12f, %.12f]" % (float(s.a), float(s.b))


def log_rat(x):
    """log of a positive rational: x = 2^k m with 2/3 <= m < 4/3, log m = 2 atanh((m-1)/(m+1))"""
    x = F(x); k = 0
    while x >= F(4, 3): x /= 2; k += 1
    while x < F(2, 3): x *= 2; k -= 1
    y = (x - 1) / (x + 1)
    def at(y, n=60):
        s = F(0); p = y; y2 = y * y
        for j in range(n):
            s += p / (2 * j + 1); p = p * y2
            p = dn(p) if p >= 0 else up(p)           # rounding is covered by the slack below
        e = abs(p) / (1 - y2) + F(n * n, DEN)
        return I.r(2 * s - 2 * e, 2 * s + 2 * e)
    return at(y) + k * at(F(1, 3)) if k else at(y)     # log 2 = 2 atanh(1/3)


def log(x):
    if isinstance(x, I): return I(log_rat(x.a).a, log_rat(x.b).b)
    return log_rat(x)


def exp_rat(t):
    t = F(t); n = 0
    while abs(t) > F(1, 4): t /= 2; n += 1
    s = I(1); p = I(1)
    for j in range(1, 30):
        p = p * t * F(1, j); s = s + p
    e = F(1, 10 ** 38); s = I.r(s.a - e, s.b + e)      # |t|^30/30! * 2 < 10^-38
    for _ in range(n): s = s * s
    return s


def exp(x):
    if isinstance(x, I): return I(exp_rat(x.a).a, exp_rat(x.b).b)
    return exp_rat(x)


def solve(f, lo, hi, n=60):
    """enclosure of the zero of an increasing function f (values f(F) are intervals)"""
    lo, hi = F(lo), F(hi)
    assert f(lo).b < 0 < f(hi).a
    for _ in range(n):
        m = (lo + hi) / 2; v = f(m)
        if v.b < 0: lo = m
        elif v.a > 0: hi = m
        else: break
    return I(lo, hi)


ok_all = True
def claim(name, ok):
    global ok_all; ok_all &= bool(ok); print(("OK   " if ok else "FAIL ") + name)


L = {n: log_rat(n) for n in (2, 3, 4, 16, 24, 36, 100)}
claim("log 4 = 2 log 2 etc. (consistency of the arithmetic)",
      abs(float((L[4] - 2 * L[2]).a)) < 1e-30 and abs(float((L[24] - 3 * L[2] - L[3]).a)) < 1e-30)

print("== Theorem 1")
p, e = F(19, 40), F(1, 20)
S = (1 - e) ** 2 * (F(1, 16) + F(1, 4) + F(1, 16))
claim("sum of squares of the weights = 1083/3200 and 3*1083 > 3200", S == F(1083, 3200) and 3 * S > 1)
T = log(1 / S) / L[3]
Dm = solve(lambda t: 2 * p ** 2 * exp(t * L[3]) + e ** 2 * exp(t * L[4]) - 1, F(1, 2), 1)
Dc = L[2] / L[3]
print("  T =", T, " D(mu) =", Dm, " D(mu') =", Dc, " sum =", Dm + Dc)
claim("T < 0.98617 < 1 and D(mu)+D(mu') > 1.349", T.lt(F(98617, 100000)) and (Dm + Dc).gt(F(1349, 1000)))
print("  q, bound eps=0, bound eps=1/20, D_q(mu)+D_q(mu'):")
for q in (F(21, 20), F(3, 2), F(2), F(3), F(5), F(10), F(100)):
    s0 = 2 * exp(-q * L[4]) + exp(-q * L[2])
    b0 = -log(s0) / ((q - 1) * L[3]); b1 = b0 - q * log(1 - e) / ((q - 1) * L[3])
    tq = solve(lambda t: 2 * exp(q * log(p)) * exp(t * L[3]) + exp(q * log(e)) * exp(t * L[4]) - 1, 0, 100)
    print("   ", q, b0, b1, tq / (q - 1) + Dc)
    claim("bound at eps = 0 is < 1", b0.lt(1))

print("== Theorem 2")
b = exp(-(Dc * L[100]))
claim("100^(-log2/log3) < 0.05472 and (1-0.05472)^2 > 8/9", b.lt(F(5472, 100000)) and (1 - F(5472, 100000)) ** 2 > F(8, 9))
B2 = (log(F(8, 3)) - 2 * log(1 - F(5472, 100000))) / L[3]
print("  bound for eps = 0.05472:", B2); claim("bound < 0.9953", B2.lt(F(9953, 10000)))
s = solve(lambda t: 1 - 2 * exp(-t * L[3]) - exp(-t * L[100]), F(1, 2), 1)
eps = exp(-(s * L[100])); print("  c = 1/100: s =", s, " eps =", eps, " bound =", (log(F(8, 3)) - 2 * log(1 - eps)) / L[3])

print("== Theorem 3")
sig = solve(lambda t: 1 - exp(-t * L[16]) - exp(-t * L[36]), F(1, 10), F(1, 2))
D2 = L[2] / L[24]; gain = log(F(9, 8)) / (2 * L[24]); tot = 2 * sig + D2
print("  sigma =", sig, " D(mu') =", D2, " sum =", tot, " gain =", gain, " bound =", tot - gain)
claim("sum in (0.6567, 0.6568), bound in (0.6382, 0.6383)", tot.gt(F(6567, 10000)) and tot.lt(F(6568, 10000)) and (tot - gain).gt(F(6382, 10000)) and (tot - gain).lt(F(6383, 10000)))

print("== Theorem 3'")
s = solve(lambda t: 1 - 2 * exp(-t * L[16]) - 2 * exp(-t * L[36]), F(1, 10), F(9, 10))
d = 2 * exp(-(s * L[16])) - 2 * exp(-(s * L[36]))
g = log(F(9, 8) * (1 - d * d)) / (2 * L[24]); tot = s + D2
print("  s =", s, " delta =", d, " sum =", tot, " gain =", g, " bound =", tot - g)
claim("delta < 1/3, sum in (0.6593,0.6594), bound < 0.6458", d.lt(F(1, 3)) and tot.gt(F(6593, 10000)) and tot.lt(F(6594, 10000)) and (tot - g).lt(F(6458, 10000)))
print("ALL OK" if ok_all else "FAILED")
