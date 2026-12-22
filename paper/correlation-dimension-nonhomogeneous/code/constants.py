"""Certified values of the constants in the paper (Python standard library only).

Every number is enclosed in an interval [lo, hi] with rational end points.
log and exp are computed from their series with explicit remainder bounds, and
all roundings go outwards.  The script prints the enclosures and stops with an
error if one of the asserted decimal expansions or inequalities is not certified.
"""
from fractions import Fraction as Q

D = 10**45                                   # rounding grid


def dn(x): return Q(x.numerator * D // x.denominator, D)
def up(x): return Q(-((-x.numerator * D) // x.denominator), D)


class I:
    def __init__(s, lo, hi=None):
        hi = lo if hi is None else hi
        s.lo, s.hi = dn(Q(lo)), up(Q(hi))
        assert s.lo <= s.hi
    def __add__(s, o): o = iv(o); return I(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o); p = [a * b for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min(p), max(p))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = iv(o); assert o.lo > 0 or o.hi < 0
        p = [a / b for a in (s.lo, s.hi) for b in (o.lo, o.hi)]
        return I(min(p), max(p))
    def __rtruediv__(s, o): return iv(o) / s


def iv(x): return x if isinstance(x, I) else I(x)


def _art(y):
    """Enclosure of 2 artanh y = log((1+y)/(1-y)) for |y| <= 1/3."""
    s, p = Q(0), y
    for n in range(60): s, p = s + p / (2 * n + 1), dn(p * y * y)
    e = Q(1, 9**60) + Q(200, D)              # tail, and rounding of the powers
    return I(2 * s - 2 * e, 2 * s + 2 * e)


L2 = _art(Q(1, 3))                           # log 2


def _log(x):
    """Enclosure of log x for a rational x > 0: log(2^k x') = k log 2 + log x'."""
    k = 0
    while x > Q(4, 3): x, k = x / 2, k + 1
    while x < Q(2, 3): x, k = x * 2, k - 1
    return k * L2 + _art((x - 1) / (x + 1))


def log(x): x = iv(x); return I(_log(x.lo).lo, _log(x.hi).hi)


def _exp(x):
    """Enclosure of exp x: Taylor polynomial at x/2^n, |x/2^n| <= 1/2, then squaring."""
    n = 0
    while abs(x) > Q(1, 2): x, n = x / 2, n + 1
    s, t = Q(1), Q(1)
    for j in range(1, 45): t = t * x / j; s += t
    e = Q(1, 10**50)                         # tail < 2 * 2^-45 / 45! < 10^-50
    r = I(s - e, s + e)
    for _ in range(n): r = r * r
    return r


def exp(x): x = iv(x); return I(_exp(x.lo).lo, _exp(x.hi).hi)
def pw(b, x): return exp(iv(x) * log(b))     # b^x


def root(f, a, b, steps=80):
    """Enclosure of the zero of an increasing function f on [a, b]."""
    a, b = Q(a), Q(b); assert f(a).hi < 0 < f(b).lo
    for _ in range(steps):
        m = dn((a + b) / 2); v = f(m)
        if v.hi < 0: a = m
        elif v.lo > 0: b = m
        else: break
    return I(a, b)


def show(name, x, digits):
    """Certify that x lies in [digits, digits + one unit in the last place]."""
    n = len(digits.split('.')[1]); u = Q(1, 10**n); d = Q(digits)
    assert d <= x.lo and x.hi <= d + u, (name, float(x.lo), float(x.hi))
    print(f'{name:58s} = {digits}...')


l2, l3, l24, l420 = log(2), log(3), log(24), log(420)

print('Theorem 1')
b = log(Q(3200, 1083)) / l3
show('(a) log(3200/1083)/log 3', b, '0.98616'); assert b.hi < 1
Dm = root(lambda x: Q(361, 800) * pw(3, x) + Q(1, 400) * pw(4, x) - 1, Q(1, 2), 1)
show('(a) D(mu)', Dm, '0.71812'); show('(a) D(mu)+D(mu\')', Dm + l2 / l3, '1.34905')
s0 = 1 - l2 / (2 * l3)
c0 = exp(log(1 - 2 * exp(l2 / 2) / 3) / s0)
show('(c) s_0', s0, '0.68453'); show('(c) largest c allowed by the proof', c0, '0.0152')

print('Theorem 2')
sg = root(lambda x: 1 - pw(16, -x) - pw(36, -x), Q(1, 10), 1)
drop = log(Q(9, 8)) / (2 * l24)
show('(b)(i) sigma', sg, '0.21934'); show('(b)(i) D(mu)+D(mu\')', 2 * sg + l2 / l24, '0.65679')
show('(b)(i) log(9/8)/(2 log 24)', drop, '0.01853')
show('(b)(i) upper bound', 2 * sg + l2 / l24 - drop, '0.63826')
s = root(lambda x: Q(1, 2) - pw(16, -x) - pw(36, -x), Q(1, 10), 1)
al = 2 * pw(16, -s)
show('(b)(ii) s', s, '0.44121'); show('(b)(ii) alpha', al, '0.58850')
assert Q(1, 3) < al.lo and al.hi < Q(2, 3)
show('(b)(ii) D(mu)+D(mu\')', s + l2 / l24, '0.65932')
bd = s + l2 / l24 - log(Q(9, 2) * al * (1 - al)) / (2 * l24)
show('(b)(ii) upper bound', bd, '0.64579'); assert bd.hi < Q(6458, 10000)

print('Remark after Theorem 2 (ratios 1/20, 1/21, 1/420)')
s = root(lambda x: Q(1, 3) - pw(20, -x) - pw(21, -x), Q(1, 10), 1)
show('s+s\'', s + log(9) / l420, '0.95707')
show('upper bound', 2 * s - log(Q(361, 81)) / l420, '0.93920')

print('Theorem 8 (q = 2, lambda = 1/4)')
show('s-log((1+sqrt 2)/2)/(2 log 4)', Q(1, 2) - log((1 + exp(l2 / 2)) / 2) / (4 * l2), '0.43211')
print('all values certified')
