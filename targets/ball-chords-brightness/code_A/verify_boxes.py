"""Curated by Paata Ivanisvili
Rigorous check (interval arithmetic with outward rounding) of the two elementary inequalities at the end of the proofs.

Notation: q = Q^(-1/2), eta = 1-q for Q <= 9, eta = 1/2 + Q/54 for Q >= 9, b = 2-a, r1 = 1-qa/2;
for Q > 9: g = 1-3q, lam = 2 g (1-q), m2(Q) = (1 + lam log 2 + lam^2/(2-lam))^(-1/g); m2(Q) = 0 for Q <= 9;
m(Q) = max(4^(-eta), m2(Q)).

Theorem 1 (chords).  For 9/4 <= Q <= 10^6, m(Q) <= a <= 1, w >= 1:
    f1 = Q a^2 ((1+w)/2)^2 + (b^4/4) / (r1 + (w-1) max(r3,0))^2  >  min(2 + 2 D1(eta), 4),
    r3 = J1/b, J1 = (2-3q)(1-a) - q a^2/4.
Theorem 2 (central sections).  For 100/81 <= Q <= 10^6, m(Q)^2 <= a <= 1, w >= 1:
    f2 = Q a w + (b^3/4) / (r1 + (w-1) max(r3,0))^2  >  min(2 + 2 D2(eta), 2.62),
    r3 = J2/b, J2 = 3(1-q) - (5/2-3q) a - q a^2/4.

Method.  1/z^2 >= 3/mu^2 - 2z/mu^3 for all z, mu > 0, and ((1+w)/2)^2 >= w.  So, if
    (T1)  2 mu^3 Q a^2 >= b^3 max(J1,0)     resp.  (T2)  2 mu^3 Q a >= b^2 max(J2,0),
then for all w >= 1
    f1 >= Q a^2 + (b^4/4)(3 mu - 2 r1)/mu^3     resp.  f2 >= Q a + (b^3/4)(3 mu - 2 r1)/mu^3.
The (Q, a) region is covered by boxes; on every box one number mu is chosen, and the condition and the
inequality are verified in interval arithmetic for all points of the box.
D1(e) = int_1^2 [(1-t^(-2e))^2 + (e/2)(1-t^(-4e))] dt (increasing in e);
D2(e) = (e/2) int_1^2 log(2-t^(-4e)) dt <= (e/2) int_1^2 (u-u^2/2+u^3/3) dt, u = 1-t^(-4e) (increasing in e).
"""
import math, sys
INF = math.inf
def dn(x, k=1):
    for _ in range(k): x = math.nextafter(x, -INF)
    return x
def up(x, k=1):
    for _ in range(k): x = math.nextafter(x, INF)
    return x
class Iv:
    __slots__ = ("a", "b")
    def __init__(s, a, b=None):
        s.a = float(a); s.b = float(a if b is None else b); assert s.a <= s.b
    def __add__(s, o): o = iv(o); return Iv(dn(s.a + o.a), up(s.b + o.b))
    __radd__ = __add__
    def __neg__(s): return Iv(-s.b, -s.a)
    def __sub__(s, o): return s + (-iv(o))
    def __rsub__(s, o): return iv(o) + (-s)
    def __mul__(s, o):
        o = iv(o); p = (s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b); return Iv(dn(min(p)), up(max(p)))
    __rmul__ = __mul__
    def inv(s): assert s.a > 0 or s.b < 0; return Iv(dn(1 / s.b), up(1 / s.a))
    def __truediv__(s, o): return s * iv(o).inv()
    def __rtruediv__(s, o): return iv(o) * s.inv()
    def __pow__(s, n):
        assert n in (2, 3, 4)
        if n == 2:
            lo = 0.0 if s.a <= 0 <= s.b else min(s.a * s.a, s.b * s.b); return Iv(max(dn(lo), 0.0), up(max(s.a * s.a, s.b * s.b)))
        if n == 3: return Iv(dn(s.a ** 3, 3), up(s.b ** 3, 3))
        return (s ** 2) ** 2
def iv(x): return x if isinstance(x, Iv) else Iv(x)
def ilog(s): return Iv(dn(math.log(s.a), 4), up(math.log(s.b), 4))
def isqrt(s): return Iv(dn(math.sqrt(s.a)), up(math.sqrt(s.b)))
def iexp(s): return Iv(dn(math.exp(s.a), 4), up(math.exp(s.b), 4))
LN2 = Iv(dn(math.log(2), 2), up(math.log(2), 2))
def pos(s): return Iv(max(s.a, 0.0), max(s.b, 0.0))
def I(m):
    """int_1^2 t^(-m) dt = (1 - e^(-s L))/s, s = m-1, L = log 2.  For |s| < 0.02 the series
    L - s L^2/2 + s^2 L^3/6 with remainder at most |s|^3 L^4/24 * e^(|s| L) is used."""
    def one(x):
        s = Iv(x) - 1
        if max(abs(s.a), abs(s.b)) < 0.02:
            r = 0.02 ** 3 / 24
            return LN2 - s * (LN2 ** 2) / 2 + (s ** 2) * (LN2 ** 3) / 6 + Iv(-r, r)
        return (1 - iexp(-(s * LN2))) / s
    return Iv(one(m.b).a, one(m.a).b)
def D1(e):
    def at(x):
        x = Iv(x); i2, i4 = I(2 * x), I(4 * x); return 1 - 2 * i2 + i4 + (x / 2) * (1 - i4)
    return Iv(at(e.a).a, at(e.b).b)
def D2up(e):
    x = Iv(e.b); a1, a2, a3 = I(4 * x), I(8 * x), I(12 * x)
    return ((x / 2) * ((1 - a1) - (1 - 2 * a1 + a2) / 2 + (1 - 3 * a1 + 3 * a2 - a3) / 3)).b
def etahat(Q):
    def at(x): return 1 - 1 / isqrt(Iv(x)) if x <= 9 else 0.5 + Iv(x) / 54
    return Iv(at(Q.a).a, at(Q.b).b)
def m2(Q):
    """lower bound of m2 on the interval Q"""
    if Q.a < 9: return 0.0
    q = 1 / isqrt(Q); g = 1 - 3 * q
    if g.a <= 1e-3: return 0.0
    lam = 2 * g * (1 - q); den = 2 * q * (4 - 3 * q)          # 2 - lam = 8q - 6q^2
    ph = 1 + lam * LN2 + (lam ** 2) / den
    return iexp(-(ilog(ph) / g)).a
def box(p, Q, a, umax):
    q = 1 / isqrt(Q); b = 2 - a; r1 = 1 - q * a / 2
    if p == 1:
        J = (2 - 3 * q) * (1 - a) - q * (a ** 2) / 4; need = (b ** 3) * pos(J); gain = Q * (a ** 2); pw = (b ** 4) / 4
    else:
        J = 3 * (1 - q) - (2.5 - 3 * q) * a - q * (a ** 2) / 4; need = (b ** 2) * pos(J); gain = Q * a; pw = (b ** 3) / 4
    mu = max(r1.b, (need.b / (2 * gain.a)) ** (1 / 3) * (1 + 1e-9)) + 1e-9
    M = Iv(mu)
    if not (2 * (M ** 3) * gain.a).a >= need.b: return False
    return (gain + pw * (3 * M - 2 * r1) / (M ** 3)).a > umax
def run(p):
    lo, hi = (2.25, 1e6) if p == 1 else (dn(1 / 0.81, 4), 1e6)
    Q0, h, nb = lo, 0.004, 0
    while Q0 < hi:
        Q1 = min(Q0 * (1 + h), hi)
        if Q0 < 9 < Q1: Q1 = 9.0
        Q = Iv(Q0, Q1); e = etahat(Q); m = max(iexp(-(2 * Iv(e.b) * LN2)).a, m2(Q))
        if p == 1: u = min((2 + 2 * D1(e)).b, 4.0) if e.b < 3 else 4.0
        else: m = dn(m * m); u = min(up(2 + up(2 * D2up(e))), 2.62) if e.b < 3 else 2.62
        todo, ok, cnt = [(m, 1.0)], True, 0
        while todo:
            a0, a1 = todo.pop(); cnt += 1
            if box(p, Q, Iv(a0, a1), u): continue
            if a1 - a0 < 1e-3 * a0: ok = False; break
            mid = 0.5 * (a0 + a1); todo += [(a0, mid), (mid, a1)]
        nb += cnt
        if ok: Q0 = Q1; h = min(1.3 * h, 0.02)
        else:
            h /= 2
            if h < 1e-6: print("p =", p, "FAILED near Q =", Q0); return False
    print("p = %d: verified for %.6g <= Q <= %.6g, %d boxes" % (p, lo, hi, nb)); return True
if __name__ == "__main__":
    r = [run(p) for p in (1, 2)]
    print("ALL VERIFIED" if all(r) else "NOT VERIFIED")
