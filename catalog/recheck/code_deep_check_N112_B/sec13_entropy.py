# Curated by Paata Ivanisvili
"""Proposition 13.2 (entropy constant 1.2296): the two scalar comparisons, in ball arithmetic.
w is the piecewise linear function of the text; H(x)=int_1^x w/u, F(x)=int_0^x w^2, G=F/x."""
from ivl import *
import time
t0 = time.time()
xs = [Fraction(s) for s in "0 .08 .25 .5 .8 1 1.5 2 3 4".split()]
ws = [Fraction(s) for s in ".254248 .365123 .476913 .600668 .729678 .811045 1.009007 1.199330 1.745 2.205".split()]
C, d, D0, B, eta = [Fraction(s) for s in ".1389 .5848 .00783 .18147 .012247".split()]
# pieces: w = al + be x
al, be = [], []
for i in range(len(xs) - 1):
    b = (ws[i + 1] - ws[i]) / (xs[i + 1] - xs[i])
    be.append(b)
    al.append(ws[i] - b * xs[i])
assert all(v > 0 for v in al + be)          # so w(x)/x is nonincreasing, w increasing
# F at the nodes, exactly
Fn = [Fraction(0)]
for i in range(len(al)):
    a, b, x0, x1 = al[i], be[i], xs[i], xs[i + 1]
    P = lambda x: a * a * x + a * b * x * x + b * b * x ** 3 / 3
    Fn.append(Fn[-1] + P(x1) - P(x0))
k = []
for i in range(len(al)):
    a, b, x0 = al[i], be[i], xs[i]
    k.append(Fn[i] - (a * a * x0 + a * b * x0 * x0 + b * b * x0 ** 3 / 3))
assert k[0] == 0
# H at nodes: H(1)=0.  g_i: H = g_i + al_i log x + be_i x on piece i
i1 = xs.index(1)
g = [None] * len(al)
g[i1] = -Q(be[i1])
for i in range(i1 + 1, len(al)):
    x0 = xs[i]
    g[i] = g[i - 1] + Q(al[i - 1] - al[i]) * Q(x0).log() + Q((be[i - 1] - be[i]) * x0)
for i in range(i1 - 1, -1, -1):
    x0 = xs[i + 1]
    g[i] = g[i + 1] + Q(al[i + 1] - al[i]) * Q(x0).log() + Q((be[i + 1] - be[i]) * x0)


def J(i, x):
    L = x.log()
    H = g[i] + Q(al[i]) * L + Q(be[i]) * x
    G = Q(al[i] ** 2) + Q(al[i] * be[i]) * x + Q(be[i] ** 2 / 3) * x * x + Q(k[i]) / x
    return Q(C) * (x * x - 1) + Q(d) * (x - 1) - L - H * H + G / 2 - Q(eta) * H


def dJx(i, x):
    """x J'(x)"""
    L = x.log()
    H = g[i] + Q(al[i]) * L + Q(be[i]) * x
    w = Q(al[i]) + Q(be[i]) * x
    G = Q(al[i] ** 2) + Q(al[i] * be[i]) * x + Q(be[i] ** 2 / 3) * x * x + Q(k[i]) / x
    return Q(2 * C) * x * x + Q(d) * x - 1 - (2 * H + Q(eta)) * w + (w * w - G) / 2


def test(i):
    def f(x):
        if J(i, x) < Q(B):
            return True
        m = arb(x.mid())
        r = J(i, m) + (dJx(i, x) / x) * (x - m)       # mean value form
        return bool(r < Q(B))
    return f


tot = 0
Lsmall, Ubig = Fraction(1, 10 ** 6), Fraction(100)
for i in range(len(al)):
    lo_, hi_ = xs[i], xs[i + 1]
    if i == 0:
        lo_ = Lsmall
    n = cover(test(i), lo_, hi_)
    tot += n
n = cover(test(len(al) - 1), xs[-1], Ubig)
tot += n
print("T4 on [1e-6,100]: ok, subintervals", tot)
# x <= 1e-6:  x J' >= -1-(2H(L)+eta) a > 0 ?  (w increasing, H increasing; G<=w^2)
x = Q(Lsmall)
H = g[0] + Q(al[0]) * x.log() + Q(be[0]) * x
v = -1 - (2 * H + Q(eta)) * Q(al[0])
assert 2 * H + Q(eta) < 0 and v > 0
# and there w^2>=G because w is increasing, and 2Cx^2+dx>=0, w>=al0
print("x<=1e-6: J increasing, lower bound of xJ':", lo(v))
# x >= 100
i = len(al) - 1
assert 2 * g[i] + Q(eta) + 2 * Q(al[i]) * Q(100).log() > 0
c2 = Q(2 * C) - 5 * Q(be[i] ** 2) / 3
c1 = Q(d) + Q(al[i] * be[i]) / 2
assert c2 < 0
# (2H+eta)w >= 2 b x (a+bx);  (w^2-G)/2 = (a b x + 2 b^2 x^2/3 - k/x)/2
# total <= (2C - 2b^2 + b^2/3) x^2 + (d -2ab + ab/2) x + |k|/(2x); the text uses the weaker coefficient d+ab/2
val = c2 * 100 * 100 + c1 * 100 + abs(Q(k[i])) / 200
assert val < 0 and c2 * 200 + c1 < 0
print("x>=100: J decreasing")
# T3
c6 = 1 / Q(6 * C)
v1 = c6.log() / 2 - Q(Fraction(1, 2)) + Q(3 * C)
assert v1 < Q(D0)
ast = ((Q(d) ** 2 + 8 * Q(C)).sqrt() - Q(d)) / (4 * Q(C))
assert ast * ast > c6
v2 = ast.log() - Q(C) * (ast * ast - 1) - Q(d) * (ast - 1)
assert v2 < Q(D0)
print("T3: maxima", up(v1), up(v2), "<", float(D0))
const = (2 * arb.pi() * arb(1).exp()).log() / 2 - Q(B + D0)
assert const > Q("1.22963")
print("entropy constant >=", lo(const))
# a(K)/n < .18934 for n>=4 : (1/2)log(2 pi e)-1.2296 + (n log(1+2/n) - log(pi n))/(2n)  and Stirling lower bound
for n in range(4, 2000):
    an = Q(Fraction(n, 2)) * (arb.pi() * (n + 2)).log() - Q(Fraction(n, 2) + 1).lgamma() - Q("1.2296") * n
    assert an / n < Q(".18934")
lim = (2 * arb.pi() * arb(1).exp()).log() / 2 - Q("1.2296")
assert lim < Q(".18934")
print("a_n/n<.18934 for 4<=n<2000 directly; limit", up(lim))
tab = [(90, 99, ".8433"), (100, 109, ".8422"), (110, 111, ".842"), (112, 115, ".84165"), (116, 118, ".841"), (119, 128, ".8405"), (129, 138, ".8398")]
for a, b, v in tab:
    for n in range(a, b + 1):
        an = Q(Fraction(n, 2)) * (arb.pi() * (n + 2)).log() - Q(Fraction(n, 2) + 1).lgamma() - Q("1.2296") * n
        assert (-an / n).exp() > Q(v), (n, v)
print("table of lower bounds of exp(-a/n): ok; time %.1fs" % (time.time() - t0))
