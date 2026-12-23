# Curated by Paata Ivanisvili
"""Paper audit 2: n = 2p, independent case, Sections 9.2-9.4, by direct enumeration for small p (exact arithmetic in Q(sqrt3); Section 8.5: check_85.py).
For all even g, h with |g|+|h| <= 2p the shape of the piece and L follow from g l1 - h l2 = 3L and L^2 = n A(s).  Then all ways to write L as a sum of
at most n sides are listed (every side of the triangle is such a sum).  The congruences of the paper are NOT used; its conclusions are compared."""
from fractions import Fraction as F
from math import isqrt, sqrt
import itertools, sys
class Z:                                                                # u + v sqrt3
    __slots__ = ('u', 'v')
    def __init__(s, u, v=0): s.u, s.v = F(u), F(v)
    def __add__(a, b): b = b if isinstance(b, Z) else Z(b); return Z(a.u+b.u, a.v+b.v)
    __radd__ = __add__
    def __neg__(a): return Z(-a.u, -a.v)
    def __sub__(a, b): return a+(-(b if isinstance(b, Z) else Z(b)))
    def __mul__(a, b): b = b if isinstance(b, Z) else Z(b); return Z(a.u*b.u+3*a.v*b.v, a.u*b.v+a.v*b.u)
    __rmul__ = __mul__
    def inv(a): n = a.u*a.u-3*a.v*a.v; return Z(a.u/n, -a.v/n)
    def pos(a):                                                          # exact sign > 0
        if a.u > 0 and a.v >= 0 or a.u >= 0 and a.v > 0: return True
        if a.u <= 0 and a.v <= 0: return False
        return (a.u*a.u > 3*a.v*a.v) == (a.u > 0)
    def f(a): return float(a.u)+float(a.v)*sqrt(3)
r3 = Z(0, 1)
def ratsqrt(q):
    if q < 0: return None
    a, b = isqrt(q.numerator), isqrt(q.denominator); return F(a, b) if a*a == q.numerator and b*b == q.denominator else None
def sqrtZ(q):                                                            # square root in Q(sqrt3) of a rational number
    s = ratsqrt(q)
    if s is not None: return Z(s)
    s = ratsqrt(q/3); return Z(0, s) if s is not None else None
def sqrtK(w):                                                            # square root of u + v sqrt3 in Q(sqrt3), if any
    if w.v == 0: return sqrtZ(w.u)
    s = ratsqrt(w.u**2-3*w.v**2)
    if s is None: return None
    for t in ((w.u+s)/2, (w.u-s)/2):
        a = ratsqrt(t)
        if a: return Z(a, w.v/(2*a))
    return None
def sums(s, L, n):                                                       # all x >= 0, sum x <= n, sum x_j s_j = L
    k = len(s); den = 1
    for q in s+[L]:
        for y in (q.u, q.v): den = den*y.denominator//__import__('math').gcd(den, y.denominator)
    U = [int(q.u*den) for q in s]; V = [int(q.v*den) for q in s]; lu, lv = int(L.u*den), int(L.v*den); fl = [q.f() for q in s]; out = []
    i, j = next((i, j) for i in range(k) for j in range(i+1, k) if U[i]*V[j]-U[j]*V[i] != 0); D = U[i]*V[j]-U[j]*V[i]; rest = [m for m in range(k) if m not in (i, j)]
    for a in range(n+1):
        if a*fl[rest[0]] > L.f()+1e-9: break
        for b in range(n+1-a):
            if a*fl[rest[0]]+b*fl[rest[1]] > L.f()+1e-9: break
            ru, rv = lu-a*U[rest[0]]-b*U[rest[1]], lv-a*V[rest[0]]-b*V[rest[1]]; p, q = ru*V[j]-U[j]*rv, U[i]*rv-ru*V[i]
            if p % D or q % D: continue
            p //= D; q //= D
            if p >= 0 and q >= 0 and a+b+p+q <= n: x = [0]*k; x[rest[0]], x[rest[1]], x[i], x[j] = a, b, p, q; out.append(tuple(x))
    return out
for p in (5, 7, 11, 13, 17, 19, 23):
    n = 2*p; ev = [(g, h) for g in range(-n, n+1, 2) for h in range(-n, n+1, 2) if abs(g)+abs(h) <= n]; res = {}
    for name in ('9.2', '9.3'):
        shapes = 0; low = None; special = []
        for g, h in ev:
            if name == '9.2': r, r1 = F(3*g*g+h*h, 24*p)-F(1, 2), F(g*h, 12*p); L = Z(g, F(h, 3))
            else: r, r1 = F(3*g*g+h*h, 12*p)-1, F(-g*h, 6*p); L = Z(g, F(-h, 3))
            x = Z(r, r1); s = [x+1, r3, x, Z(2)] if name == '9.2' else [x+2, r3, x, Z(1)]
            if not (x.pos() and L.pos()): continue
            A = 4*x+2 if name == '9.2' else 2*x+2; d = L*L-n*A; assert d.u == d.v == 0; shapes += 1
            if g % p == 0 and h % p == 0: special.append((g, h)); continue
            for y in sums(s, L, n):
                if name == '9.2' and y[0]-y[2] < 2: continue              # x_1 - x_3 >= 2, from the ends of the sides
                if name == '9.3' and y[0]+y[2] == 0: continue             # a side without bases is impossible
                B = y[0]+y[2]; low = B if low is None else min(low, B)
        res[name] = (shapes, 'least number of bases on a side: %s' % low, 'left:', special)
    shapes = 0; left = []
    for g, h in ev:                                                       # 9.4: (h^2+n) t^2 + 2(gh/sqrt3-n) t + g^2/3-n = 0, t = x/z
        b = Z(-n, F(g*h, 3)); sq = sqrtK(Z(n)*(Z(2*n+h*h-F(g*g, 3), F(-2*g*h, 3))))
        if sq is None: continue
        for sg in (1, -1):
            t = (sg*sq-b)*F(1, h*h+n); L = h*t+Z(0, F(g, 3))
            if t.pos() and (Z(1)-t).pos() and L.pos(): shapes += 1; left.append((g, h))
    res['9.4'] = (shapes, left)
    print('p =', p); [print('   ', k, v) for k, v in res.items()]
