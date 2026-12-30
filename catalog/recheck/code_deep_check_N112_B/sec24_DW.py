# Curated by Paata Ivanisvili
"""Section 24.2, projected test: pointwise inputs for D_W.  W(R)=u(R)R^{3/2}exp(.825(1-R^2)), u=1+.6(R-A)_+^2.
(1-W)^4 <= .012 R (1-R^2)^2 for R>=.78;  (1-W)^2 <= b R^3 |1-R^2|^{4/3}, b=.043 for R>=.78, b=.020 for R>=.83;  1<=A<=1.16, R<=2.52."""
from ivl import *


def W(R, A):
    d = R - A
    if d > 0:
        u = 1 + Q("0.6") * d * d
    elif d < 0:
        u = arb(1)
    else:
        dd = arb(0).union(arb(d.upper())); u = 1 + Q("0.6") * dd * dd
    return u * R * R.sqrt() * (Q("0.825") * (1 - R * R)).exp()


def go(test, r0, r1):
    st = [(Fraction(1), Fraction(116, 100), r0, r1)]; n = 0
    while st:
        a1, a2, b1, b2 = st.pop()
        A, R = fival(a1, a2), fival(b1, b2)
        if test(R, A):
            n += 1; continue
        assert n < 10 ** 6 and (b2 - b1) > Fraction(1, 10 ** 9)
        if (a2 - a1) > (b2 - b1) and b2 > 1:
            m = (a1 + a2) / 2; st += [(a1, m, b1, b2), (m, a2, b1, b2)]
        else:
            m = (b1 + b2) / 2; st += [(a1, a2, b1, m), (a1, a2, m, b2)]
    return n


T1 = lambda R, A: bool(Q("0.012") * R * (1 - R * R) ** 2 > (1 - W(R, A)) ** 4)
T2 = lambda b: (lambda R, A: bool(Q(b) ** 3 * R ** 9 * (1 - R * R) ** 4 > (1 - W(R, A)) ** 6))
e = Fraction(1, 50)
c = [go(T1, Fraction(78, 100), 1 - e), go(T1, 1 + e, Fraction(252, 100)), go(T2("0.043"), Fraction(78, 100), 1 - e), go(T2("0.043"), 1 + e, Fraction(252, 100)), go(T2("0.020"), Fraction(83, 100), 1 - e), go(T2("0.020"), 1 + e, Fraction(252, 100))]
# near R=1: |1-W| <= D|R-1| with D = sup|W'| on [.98,1.02] (u'<=1.2*.02), and |1-R^2| >= 1.98|R-1|
R = fival(1 - e, 1 + e)
u = 1 + Q("0.6") * fival(0, e) ** 2
g = R * R.sqrt() * (Q("0.825") * (1 - R * R)).exp()
D = abs(g * u * (Q("1.5") / R - Q("1.65") * R) + g * Q("1.2") * fival(0, e))
s = Q(e)
assert D ** 4 * s ** 2 < Q("0.012") * R * Q("1.98") ** 2                                     # s^4 D^4 <= .012 R (1.98 s)^2
assert D ** 6 * s ** 2 < Q("0.020") ** 3 * R ** 9 * Q("1.98") ** 4                            # s^6 D^6 <= b^3 R^9 (1.98 s)^4
print("D_W inputs verified; boxes", c)
