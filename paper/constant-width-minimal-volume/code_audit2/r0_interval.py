"""The number r_0 of (1.2), Theorem 1.5 and Lemma 6.4.  Own interval arithmetic: integers scaled by 10^D, every root rounded down and up, no floating point.
(1) least positive root of P(x) = 8x^6-76x^4+54x^2+1, exact signs;  (2) max over A of (a^(2/3)+b^(2/3))^(3/2)/2, branch and bound over the whole arc;
(3) the same maximum from one point of A (lower bound) and from one triangle T(alpha,beta) that contains A (upper bound, Hoelder);  (4) the maximum is a root of P: exact elimination."""
from fractions import Fraction as Q
from math import isqrt
D = 40; S = 10**D


def cdiv(a, b): return -((-a)//b)
def icbrt(n):
    if n == 0: return 0
    x = 1 << -(-n.bit_length()//3)
    while True:
        y = (2*x+n//(x*x))//3
        if y >= x: break
        x = y
    while x**3 > n: x -= 1
    while (x+1)**3 <= n: x += 1
    return x


# numbers >= 0 are pairs (lo, hi) of integers, value in [lo/S, hi/S]
def sqrt_(I): lo = isqrt(I[0]*S); hi = isqrt(I[1]*S); return lo, hi+1
def cbrt_(I): lo = icbrt(I[0]*S*S); hi = icbrt(I[1]*S*S); return lo, hi+1
def mul(I, J): return I[0]*J[0]//S, cdiv(I[1]*J[1], S)
def add(I, J): return I[0]+J[0], I[1]+J[1]
def sub(I, J): return max(I[0]-J[1], 0), max(I[1]-J[0], 0)
def pt(q): q = Q(q); return q.numerator*S//q.denominator, cdiv(q.numerator*S, q.denominator)
def two3(I): c = cbrt_(I); return mul(c, c)
def show(I, k=16): return '[%s, %s]' % (('%d.%0*d' % (I[0]//S, D, I[0] % S))[:k+2], ('%d.%0*d' % (I[1]//S, D, I[1] % S))[:k+2])


R2 = sqrt_(pt(2))
P = lambda x: 8*x**6-76*x**4+54*x**2+1
x1, x2 = Q(89071, 10**5), Q(89072, 10**5)
print('(1) P(0.89071) = %.3e > 0, P(0.89072) = %.3e < 0: %s' % (P(x1), P(x2), P(x1) > 0 > P(x2)))
# p(y) = 8y^3-76y^2+54y+1 is concave for y <= 19/6 and p(0) = 1, so p > 0 on [0, x1^2]: the least positive root is in (x1, x2)
assert P(x1) > 0 > P(x2) and x2**2 < Q(19, 6)
lo, hi = x1, x2
while hi-lo > Q(1, 10**30): m = (lo+hi)/2; lo, hi = (m, hi) if P(m) > 0 else (lo, m)
root = (pt(lo)[0], pt(hi)[1]); print('    least positive root of P in', show(root, 28))


def arc(b): return sqrt_(sub(pt(4), mul(add(b, R2), add(b, R2))))      # a on the arc a^2+(b+sqrt2)^2 = 4, decreasing in b
def half32(I): return tuple(x//2 if i == 0 else cdiv(x, 2) for i, x in enumerate(mul(I, sqrt_(I))))


# (2) f is increasing in a and in b, so its maximum over A is on the arc 0 <= b <= 2-sqrt2.  On a cell b1 <= b <= b2: a <= a(b1), b <= b2.
best = (0, 0); cells = [(Q(0), Q(5858, 10**4)+Q(1, 10**4))]; done = 0; tol = Q(1, 10**7); up = 0
assert pt(cells[0][1])[0] > S*2-R2[0]
while cells:
    b1, b2 = cells.pop(); mid = (b1+b2)/2; done += 1
    if pt(mid)[1] <= 2*S-R2[1]:                                          # mid is a point of A
        v = half32(add(two3(arc(pt(mid))), two3(pt(mid))))
        if v[0] > best[0]: best = v
    u = half32(add(two3(arc(pt(b1))), two3(pt(b2))))[1]
    if u <= best[0]+tol*S: up = max(up, u)
    else: cells += [(b1, mid), (mid, b2)]
print('(2) max of f/2 over A in %s, %d cells' % (show((best[0], max(up, best[0])), 14), done))

# (3) one point of A and one triangle: a/alpha+b/beta <= 1 on A holds if alpha*(beta+sqrt2) >= 2*sqrt(alpha^2+beta^2)
b0 = Q(274268, 10**6)
import itertools
def lowb(b): return half32(add(two3(arc(pt(b))), two3(pt(b))))
step = Q(1, 10**7)
for _ in range(60):
    while True:
        c = max((b0-step, b0, b0+step), key=lambda b: lowb(b)[0])
        if c == b0: break
        b0 = c
    step /= 4
    if step < Q(1, 10**22): break
    b0 = Q(round(b0*10**24), 10**24)
L = lowb(b0); a0 = arc(pt(b0))
# tangent of the circle at (a0,b0): a0*a+(b0+sqrt2)*(b+sqrt2) = 4, so alpha = (4-sqrt2*(b0+sqrt2))/a0, beta = (4-sqrt2*(b0+sqrt2))/(b0+sqrt2)
s_ = add(pt(b0), R2); c_ = sub(pt(4), mul(R2, s_)); inv = lambda I: (S*S//I[1], cdiv(S*S, I[0]))
al, be = mul(c_, inv(a0)), mul(c_, inv(s_)); al = (al[1]+S//10**25, )*2; be = (be[1]+S//10**25, )*2                                   # exact rational numbers, slightly enlarged
lhs = mul(al, add(be, R2))[0]; rhs = 2*sqrt_(add(mul(al, al), mul(be, be)))[1]; assert lhs >= rhs, 'the triangle does not contain A'
U = sqrt_(add(mul(al, al), mul(be, be)))[1]
enc = (L[0], cdiv(U, 2)); print('(3) lower bound from the point b_0 = %.9f, a_0 = %.9f; upper bound from alpha = %.9f, beta = %.9f:' % (b0, a0[0]/S, al[0]/S, be[0]/S)); print('    max of f/2 over A in', show(enc, 28))
assert enc[0] <= root[1] and root[0] <= enc[1] and x1*S < enc[0] and enc[1] < x2*S and best[0] <= enc[1] and enc[0] <= max(up, best[0])
l23 = two3(a0); lam = l23[0]/(l23[0]+two3(pt(b0))[0]); print('    lambda = %.6f; r_0 = 0.89071... : %s' % (lam, enc[0]*10**5//S == enc[1]*10**5//S == 89071))

# (4) A^2 = u, b = B^3, critical point: A^4 = B^4+sqrt2*B, constraint A^6+(B^3+sqrt2)^2 = 4, 4x^2 = (A^2+B^2)^3
import sympy as sp
u, B, y, r = sp.symbols('u B y r')
e1, e2, e3 = u**2-B**4-r*B, u**3+(B**3+r)**2-4, (u+B**2)**3-4*y
r1 = sp.resultant(e1, e2, u); r2 = sp.resultant(e1, e3, u)
g = sp.resultant(sp.expand(r1), sp.expand(r2), B); g = sp.resultant(sp.expand(g), r**2-2, r); fac = sp.factor_list(sp.Poly(sp.expand(g), y))[1]
p = sp.Poly(8*y**3-76*y**2+54*y+1, y); ok = [f for f, k in fac if sp.rem(sp.Poly(f, y), p).is_zero]
near = [f.as_expr() for f, k in fac if any(abs(complex(z)-float(root[0]/S)**2) < 1e-6 for z in sp.Poly(f, y).nroots(n=20))]
print('(4) factors of the eliminant in y = x^2 that vanish at r_0^2:', near, '| p divides the eliminant:', bool(ok))
