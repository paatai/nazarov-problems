# Curated by Paata Ivanisvili
"""Independent certificate for Lemma 11.2 in exact rational interval arithmetic (fractions; no floating point in the proof part).

On the curve rho = 1 use the parameter p^2 = s in [0,1] and u = +-(1-s^2)^{1/3}; to avoid roots take the variable u and an enclosure of
s = sqrt(1-u^6) by rational square-root bounds.  f0 = (5/4)u^4 - 5 u s + s(2u^5 S + v S') - (1/4)((1+4v/3)S - (2/3)u v S')^2, v = 1-u^6.
The formulas for gamma_u p and gamma_p were re-derived symbolically (see `sym()`)."""
from fractions import Fraction as Fr
from math import isqrt
c = [Fr(-108, 100), Fr(180, 100), Fr(45, 100), Fr(25, 100), Fr(55, 100)]
DEN = 10 ** 24
def dn(x): return Fr((x.numerator * DEN) // x.denominator, DEN)
def up(x): return -dn(-x)
class I:
    __slots__ = ("a", "b")
    def __init__(s, a, b=None): s.a = Fr(a); s.b = Fr(a if b is None else b)
    def r(s): return I(dn(s.a), up(s.b))
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(s.a + o.a, s.b + o.b).r()
    __radd__ = __add__
    def __neg__(s): return I(-s.b, -s.a)
    def __sub__(s, o): o = o if isinstance(o, I) else I(o); return s + (-o)
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o); v = [s.a * o.a, s.a * o.b, s.b * o.a, s.b * o.b]; return I(min(v), max(v)).r()
    __rmul__ = __mul__
    def pw(s, k):                       # monotone powers
        if k % 2 or s.a >= 0: return I(s.a ** k, s.b ** k).r()
        if s.b <= 0: return I(s.b ** k, s.a ** k).r()
        return I(0, max(s.a ** k, s.b ** k)).r()
def sqrt_iv(x):
    lo = max(Fr(0), x.a); hi = max(Fr(0), x.b); D2 = DEN
    f = lambda t: Fr(isqrt((t.numerator * D2 * D2) // t.denominator), D2)
    return I(f(lo), f(hi) + Fr(1, D2) * 2)
def f0(u):
    v = 1 - u.pw(6); v = I(max(Fr(0), v.a), min(Fr(1), v.b)); s = sqrt_iv(v)
    S = c[4]; S = I(S)
    for k in (3, 2, 1, 0): S = S * u + c[k]
    S1 = I(4 * c[4])
    for k in (3, 2, 1): S1 = S1 * u + k * c[k]
    gp = (1 + Fr(4, 3) * v) * S - Fr(2, 3) * u * v * S1
    return Fr(5, 4) * u.pw(4) - 5 * u * s + s * (2 * u.pw(5) * S + v * S1) - Fr(1, 4) * gp.pw(2)
def verify(lo, hi, tgt, d=0):
    global cnt
    if f0(I(lo, hi)).a >= tgt: cnt += 1; return True
    if d > 45: print("FAIL", float(lo), float(hi)); return False
    m = (lo + hi) / 2
    return verify(lo, m, tgt, d + 1) and verify(m, hi, tgt, d + 1)
def sym():
    import sympy as sp
    u, p = sp.symbols("u p", positive=True); C = sp.symbols("c0:5"); rho = (u ** 6 + p ** 4) ** sp.Rational(1, 12); X = u / rho ** 2
    g = p * rho ** 4 * sum(C[k] * X ** k for k in range(5))
    v = sp.Symbol("v", positive=True); S = sum(C[k] * u ** k for k in range(5)); S1 = sp.diff(S, u)
    import random
    ok = True
    for t in range(6):                  # numerical identity on the curve with 40 digits (both sides algebraic)
        uu = sp.Float(random.uniform(0.05, 0.98), 40); vv = 1 - uu ** 6; pp = vv ** sp.Rational(1, 4); sub = {u: uu, p: pp}; cs = {C[k]: sp.Rational(random.randint(-9, 9), 7) for k in range(5)}
        a1 = (sp.diff(g, u) * p).subs(cs).evalf(40, subs=sub) - (sp.sqrt(vv) * (2 * uu ** 5 * S + vv * S1)).subs(cs).evalf(40, subs={u: uu})
        a2 = sp.diff(g, p).subs(cs).evalf(40, subs=sub) - ((1 + 4 * vv / 3) * S - sp.Rational(2, 3) * u * vv * S1).subs(cs).evalf(40, subs={u: uu})
        ok = ok and abs(a1) < 1e-30 and abs(a2) < 1e-30
    return ok
if __name__ == "__main__":
    print("derivative formulas on the curve:", sym())
    cnt = 0; n = 128
    ok = all(verify(Fr(-1) + Fr(2 * k, n), Fr(-1) + Fr(2 * k + 2, n), Fr(1, 25)) for k in range(n))
    print("exact rational certificate f0 >= 1/25 on [-1,1]:", ok, "boxes", cnt)
