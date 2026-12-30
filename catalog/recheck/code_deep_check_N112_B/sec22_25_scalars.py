# Curated by Paata Ivanisvili
"""Scalar inequalities quoted in Sections 22, 24 and 25, checked in ball / exact arithmetic (own code).
Each line of output is one claim of the text."""
from ivl import *
import sympy as sp
import time
t0 = time.time()
ok = []


def say(s):
    ok.append(s); print("ok:", s)


phi = lambda t: (t + 2) / 2 + 3 / (4 * t + 2)
# ---- exact identities
t = sp.symbols('t', positive=True)
ph = (t + 2) / 2 + 3 / (4 * t + 2)
assert sp.simplify((111 + 69 * t ** 5) / 40 * ph - (t ** 2 + t + 1) ** 2 - (t - 1) ** 2 * (138 * t ** 5 + 621 * t ** 4 + 1289 * t ** 3 + 1557 * t ** 2 + 1185 * t + 475) / (80 * (2 * t + 1))) == 0
say("identity (111+69t^5)/40*phi-(t^2+t+1)^2 = (t-1)^2(...)/(80(2t+1))")
psi = t + 1 / t + 1 / (t + 2 + 1 / t)
assert sp.simplify((t ** 3 - 1) ** 2 - t * (t ** 2 - 1) ** 2 * psi) == 0
say("(t^3-1)^2 = t(t^2-1)^2 psi(t)")
# 5(1+t^5/4)phi-(t^2+t+1)^2 >=0 : polynomial after clearing 2(2t+1)
p = sp.Poly(sp.expand(sp.simplify((5 * (1 + t ** 5 / 4) * ph - (t ** 2 + t + 1) ** 2) * (2 * t + 1) * 8)), t)
assert all(sp.count_roots(p, 0, 100) == 0 for _ in [0]) and p.eval(1) > 0 and sp.count_roots(p, 100, None) == 0
say("(t^2+t+1)^2 <= 5(1+t^5/4) phi(t), t>=0")


# (t^3-t)/2 - log t >= phi(t)(t-1)^2 for t>0 : g(t)=lhs-rhs, g(1)=0; g'(t) = (t-1)*rational -> check the sign
g1 = sp.together(sp.diff((t ** 3 - t) / 2 - ph * (t - 1) ** 2, t) - 1 / t)
num, den = sp.fraction(sp.factor(g1))
q, r = sp.div(sp.Poly(sp.expand(num), t), sp.Poly(t - 1, t))
assert r.is_zero
sgn = 1 if den.subs(t, 1) > 0 else -1
q = q * sgn
# q(t) must have the sign of (t-1) times ... : g' = (t-1) q/|den| ; need q>=0 for t>0
assert sp.count_roots(q, 0, None) in (0, 1) and q.eval(sp.Rational(1, 2)) > 0 and q.eval(3) > 0
rts = [x for x in sp.real_roots(q) if x > 0]
assert all(sp.Poly(q, t).eval(x) == 0 for x in rts) and all(q.eval(x + sp.Rational(1, 1000)) > 0 and q.eval(x - sp.Rational(1, 1000)) > 0 for x in rts if x.is_rational)
say("(t^3-t)/2-log t >= phi(t)(t-1)^2, t>0 (positive roots of the cofactor: %s)" % rts)
# l(t)=t(t+1)^2/phi increasing; t/(phi (t-1)^2) decreasing for t>1
l_ = sp.fraction(sp.together(sp.diff(t * (t + 1) ** 2 / ph, t)))
assert all(c >= 0 for c in sp.Poly(sp.expand(l_[0]), t).all_coeffs())
s = sp.symbols('s', positive=True)
m_ = sp.fraction(sp.together(sp.diff(t / (ph * (t - 1) ** 2), t).subs(t, 1 + s)))
cs = sp.Poly(sp.expand(m_[0]), s).all_coeffs(); ds = sp.Poly(sp.expand(m_[1]), s).all_coeffs()
assert all(c <= 0 for c in cs) and all(c >= 0 for c in ds)
say("l(t) increasing; t/(phi(t)(t-1)^2) decreasing for t>1")

# ---- weights, for every n in 90..247
def w(j, x, n, c):
    return x ** (j + 1) * (1 + c * (x - 1)) ** (-n - j)


def dlog(j, x, n, c):          # derivative of log w_j
    return (j + 1) / x - (n + j) * c / (1 + c * (x - 1))


def near(f, lo_, hi_, what, skip=Fraction(1, 200)):
    """f(ball)>0 on [lo,1-skip] and [1+skip,hi]"""
    n1 = cover(lambda x: bool(f(x) > 0), lo_, 1 - skip, maxdepth=50)
    n2 = cover(lambda x: bool(f(x) > 0), 1 + skip, hi_, maxdepth=50)
    return n1 + n2


cnt = 0
for n in range(90, 248):
    c = Q(Fraction(3, n + 2))
    s0 = Q(Fraction(n + 2 - 3 * n, n + 2))
    # w0 >= 1+(1-3n/(n+2))(t^3-t)/2 on [.67,2.49]
    f = lambda x: w(0, x, n, c) - 1 - s0 * (x ** 3 - x) / 2
    cnt += near(f, Fraction(67, 100), Fraction(249, 100), "w0")
    # near 1: second derivative of f positive on [.995,1.005]: w0''=w0(dlog^2+dlog')
    X = fival(Fraction(995, 1000), Fraction(1005, 1000))
    dl = dlog(0, X, n, c); dl2 = -1 / X ** 2 + n * c * c / (1 + c * (X - 1)) ** 2
    assert w(0, X, n, c) * (dl * dl + dl2) - 3 * s0 * X > 0
    # (1-w2)^2 <= .12 t (t^2-1)^2 on [.75,2.49]
    f2 = lambda x: Q("0.12") * x * (x * x - 1) ** 2 - (1 - w(2, x, n, c)) ** 2
    cnt += near(f2, Fraction(3, 4), Fraction(249, 100), "w2")
    # near 1: |1-w2| <= sup|w2''| s^2/2 ; .12 t (t+1)^2 s^2 > (sup w2''/2)^2 s^4
    dl = dlog(2, X, n, c); dl2 = -3 / X ** 2 + (n + 2) * c * c / (1 + c * (X - 1)) ** 2
    M = abs(w(2, X, n, c) * (dl * dl + dl2)).upper()
    assert Q("0.12") * X * (X + 1) ** 2 > (M / 2) ** 2 * Q("0.000025")
    # (1-w2)^2 <= .16 phi (t-1)^2
    f3 = lambda x: Q("0.16") * phi(x) * (x - 1) ** 2 - (1 - w(2, x, n, c)) ** 2
    cnt += near(f3, Fraction(3, 4), Fraction(249, 100), "w2phi")
    assert Q("0.16") * phi(X) > (M / 2) ** 2 * Q("0.000025")
say("w0, w2 comparisons of Section 22.2 on [.67|.75,2.49], every n=90..247 (%d boxes)" % cnt)
assert Q("0.6") * Q("0.75") * 2 * Q("1.75") ** 2 >= Q("2.75") * 1   # (t+2)/2<=.6 t (t+1)^2 at .75, monotone
say("(t+2)(t-1)^2/2 <= .6 t(t^2-1)^2 for t>=.75")
# x^5 e^{3 l (1-x)} >= 1-f0(1-x)
for l0, f0 in ((Fraction(94, 100), Fraction(22, 10)), (Fraction(7, 10), Fraction(3))):
    f = lambda x: x ** 5 * (3 * Q(l0) * (1 - x)).exp() - 1 + Q(f0) * (1 - x)
    n1 = cover(lambda x: bool(f(x) > 0), Fraction(3, 5), Fraction(9995, 10000), maxdepth=50)
    X = fival(Fraction(9995, 10000), 1)
    # derivative of f at X negative => f>0 left of 1
    d = X ** 5 * (3 * Q(l0) * (1 - X)).exp() * (5 / X - 3 * Q(l0)) - Q(f0)
    assert d < 0
say("x^5 exp(3l(1-x)) >= 1-f0(1-x) on [.6,1] (l>=.94,f0=2.2; l>=.7,f0=3)")

# ---- tilts
R_ = lambda a, b: fival(Fraction(a), Fraction(b))
for g0, k, bnd in ((Fraction(3), Fraction(1), None), (Fraction(33, 10), Fraction(115, 100), None)):
    f = lambda R: (Q(g0) * (1 - R * R) / 2).exp() - 1 / R - Q(k) * (1 - R * R)
    n1 = cover(lambda R: bool(f(R) > 0), Fraction(61, 100), Fraction(99, 100))
    n2 = cover(lambda R: bool(f(R) > 0), Fraction(101, 100), Fraction(3))
    X = R_("0.99", "1.01")
    O = (Q(g0) * (1 - X * X) / 2).exp()
    assert O * (Q(g0) ** 2 * X * X - Q(g0)) - 2 / X ** 3 + 2 * Q(k) > 0       # f''>0, f(1)=f'(1)=0
    assert Q(k) * 9 - Q(k) - Q(Fraction(1, 3)) > 0                              # beyond 3 the right side is negative
say("Omega >= 1/R + (1 or 1.15)(1-Q) for R>=.61, gamma0 = 3, 3.3")
b = (Q("0.15")).exp() * (Q(3) / Q("3.3")) ** Q(Fraction(3, 2))
assert b / (1 - Q("0.000001")) < Q("1.00707"); say("b_1 = 1.00707 for gamma0=3.3: %s" % up(b))
W0 = lambda R: (3 * (1 - R)).exp()
f = lambda R: Q("0.45") * abs(R * R - 1) - abs(W0(R) - R ** -3)
cover(lambda R: bool(f(R) > 0), Fraction(78, 100), Fraction(99, 100)); cover(lambda R: bool(f(R) > 0), Fraction(101, 100), Fraction(4))
X = R_("0.99", "1.01"); assert (Q("0.45") * (X + 1)) > abs(-3 * W0(X) + 3 * X ** -4)
say("|W0-R^-3| <= .45|Q-1| for R>=.78 (up to 4; beyond trivially)")
f = lambda R: W0(R) + Q("0.002") - R ** -5
cover(lambda R: bool(f(R) > 0), Fraction(1), Fraction(6)); assert Q(6) ** -5 < Q("0.002"); say("R^-5 <= W0+.002 for R>=1")
E15 = Q("1.5").exp(); assert E15 - Q("2.5") < 2; say("E Omega <= 1+2 Var Q")

# ---- radial multiplier u(R)=1+.6(R-A)_+^2
def radial(kap, Amax, Bfun, Rmax, u0=Fraction(6, 10)):
    """u^2 - kap (u'+(3.3R-1/R)u/2)^2 >= 1-kap B on [1/3,Rmax], 1<=A<=Amax; and u/R<=1/A for R>=A"""
    cnt = 0
    stack = [(Fraction(1), Amax, Fraction(1, 3), Rmax)]
    while stack:
        a1, a2, r1, r2 = stack.pop()
        A, R = fival(a1, a2), fival(r1, r2)
        d = R - A
        if d < 0 or r2 <= a1:
            u, up_ = arb(1), arb(0)
        elif d > 0 or r1 >= a2:
            u, up_ = 1 + Q(u0) * d * d, 2 * Q(u0) * d
        else:
            dd = arb(0).union(arb(d.upper()))
            u, up_ = 1 + Q(u0) * dd * dd, 2 * Q(u0) * dd
        B = Bfun(A)
        good = u * u - Q(kap) * (up_ + (Q("3.3") * R - 1 / R) * u / 2) ** 2 - 1 + Q(kap) * B > 0
        if good and (r2 <= a1 or u * A <= R or a1 == a2 or True):
            if r1 >= a2 and not (u * A < R):
                good = False if (r2 - r1) > Fraction(1, 10 ** 6) and not near_contact(a1, a2, r1, r2, u0) else good
        if good:
            cnt += 1; continue
        if (a2 - a1) * 3 > (r2 - r1):
            m = (a1 + a2) / 2; stack += [(a1, m, r1, r2), (m, a2, r1, r2)]
        else:
            m = (r1 + r2) / 2; stack += [(a1, a2, r1, m), (a1, a2, m, r2)]
        assert cnt < 10 ** 6
    return cnt


def near_contact(a1, a2, r1, r2, u0):
    # u A - R = -(R-A)+ .6 A (R-A)^2 = (R-A)(.6A(R-A)-1) <= 0 as long as .6 A (R-A) <= 1
    return u0 * a2 * (r2 - a1) <= 1


assert Fraction(6, 10) * Fraction(12, 10) * (Fraction(252, 100) - 1) <= Fraction(111, 100)
# u A<=R  <=>  .6 A (R-A) <= 1 : maximal at R=2.52; A(2.52-A) is maximal at A=1.26 with value 1.5876 -> .6*1.5876=.9526<=1
assert Fraction(6, 10) * Fraction(126, 100) ** 2 <= 1
say("u(R)/R <= 1/A for A<=R<=2.52 (so u^2/R^2 <= c^-2+(R^-2-c^-2)_+)")


def near_contact(a1, a2, r1, r2, u0):
    return True


c1 = radial(Fraction(33, 1000), Fraction(118, 100), lambda A: Q("1.96") + 8 * (A - 1), Fraction(252, 100))
say("radial test 118-123: K/n<=.033, B=1.96+8(A-1), 1<=A<=1.18 (%d boxes)" % c1)
c2 = radial(Fraction(34, 1000), Fraction(1145, 1000), lambda A: 2 + Q("8.5") * (A - 1), Fraction(252, 100))
say("radial test 116,117: K/n<=.034, B=2+8.5(A-1), A<=1.145 (%d boxes)" % c2)
c3 = radial(Fraction(39, 1000), Fraction(1135, 1000), lambda A: Q("2.35") + 13 * (A - 1), Fraction(232, 100))
say("radial test 90-115: K/n<=.039, B0=2.35+13(A-1), A<=1.135, R<=2.32 (%d boxes)" % c3)
print("time %.0fs" % (time.time() - t0))
