# Curated by Paata Ivanisvili
"""Scalar facts used in Appendices B and C (Arb interval subdivision + elementary tails)."""
from base import *
ctx.prec = 128
def sub(f, lo, hi, dmax=44):
    """f(ball) returns an enclosure; proves f > 0 on [lo,hi] by bisection"""
    st = [(Fr(lo), Fr(hi), 0)]; c = 0
    while st:
        a, b, d = st.pop()
        if gt(f(A(a).union(A(b))), 0): c += 1; continue
        assert d < dmax, (float(a), float(b)); m = (a+b)/2; st += [(a, m, d+1), (m, b, d+1)]
    return c
W = lambda R: (3*(1-R)).exp(); Om = lambda R: (A(Fr(3, 2))*(1-R*R)).exp()
def second_order(F, D2F, name, lo, hi, eps=Fr(1, 64)):
    """F(1)=F'(1)=0: F'' > 0 near 1, F > 0 elsewhere on [lo,hi]"""
    c = sub(F, lo, 1-eps) + sub(F, 1+eps, hi) + sub(D2F, 1-eps, 1+eps); print(name, "PROVED, pieces", c)

# (i) Omega >= 1/R + 1 - R^2, R >= .61  (trivial once the right side is <= 0, i.e. R >= 1.33)
assert lt(A(Fr(1, 1)/Fr('1.33')) + 1 - A(Fr('1.33'))**2, 0)
f = lambda R: Om(R) - 1/R - 1 + R*R
d2 = lambda R: Om(R)*(9*R*R-3) - 2/R**3 + 2
second_order(f, d2, "(i)   e^{1.5(1-R^2)} >= 1/R+1-R^2 on [.61,oo):", Fr('.61'), Fr('1.33'))
# (ii) 2.4(1-R^2)^2 + 1 + 1.5(1-R^2) - W >= 0 for R >= .8; beyond 8 the polynomial exceeds 1 > W
f = lambda R: A(Fr('2.4'))*(1-R*R)**2 + 1 + A(Fr(3, 2))*(1-R*R) - W(R)
d2 = lambda R: A(Fr('2.4'))*(12*R*R-4) - 3 - 9*W(R)
second_order(f, d2, "(ii)  W-1-1.5(1-R^2) <= 2.4(1-R^2)^2 on [.8,8]:", Fr('.8'), 8)
# for R>=8: with s=R^2-1>=63: 2.4 s^2 - 1.5 s + 1 > 1 >= W
# (iii) .1(1-R^2)^2 (W+.002) >= (W-R^-3)^2 : both sides ~ (R-1)^2; divide by (R-1)^2
def ratio(R):                                     # (W-R^-3)/(R-1), smooth; mean value form near 1
    return None
f3 = lambda R: (1-R*R)**2/10*(W(R)+A(Fr('.002'))) - (W(R)-R**-3)**2
# near R=1: W-R^-3 = O((R-1)^2): |W-R^-3| <= (R-1)^2/2 sup|9W-12R^-5|, so f3>0 if .1(1+R)^2(W+.002) > (R-1)^2/4 sup^2
def near(R):
    s = abs(9*W(R)-12*R**-5); return (1+R)**2/10*(W(R)+A(Fr('.002'))) - (R-1)**2/4*s**2
e = Fr(1, 16)
c = sub(near, 1-e, 1+e) + sub(f3, Fr('.8'), 1-e) + sub(f3, 1+e, 8)
print("(iii) (W-R^-3)^2/(W+.002) <= .1(1-R^2)^2 on [.8,8]: PROVED, pieces", c)
# R >= 8 : |W-R^-3| <= R^-3 <= 1/512 (W<R^-3), so left <= R^-6/.002 <= 500/512^2 < .1*63^2
assert Fr(500, 512**2) < Fr(1, 10)*63**2
# (iv) R^-5 <= W + .002 for R >= 1 : near 1 use derivative of W-R^-5: -3W+5R^-6 >0
c = sub(lambda R: -3*W(R)+5*R**-6, 1, Fr('1.1')) + sub(lambda R: W(R)+A(Fr('.002'))-R**-5, Fr('1.1'), 4)
assert Fr(1, 4**5) < Fr('.002')
print("(iv)  R^-5 <= W+.002 on [1,oo): PROVED, pieces", c)
# (v) .31 constant: 2 kappa_{n-1}/kappa_n (n/(n+2))^{n/2} <= .31 sqrt n for n = 47..474
assert all(lt(2*kappa(n-1)/kappa(n)*A(Fr(n, n+2))**A(Fr(n, 2)), A(Fr('.31'))*A(n).sqrt()) for n in range(47, 475))
print("(v)   joint density constant .31: PROVED for n = 47..474")
