# Curated by Paata Ivanisvili
"""Second verification of the certificates in p8_n4_certificates.json (n = 4), independent of p8_n4.py: no linear programming, no Taylor forms, other arithmetic
(mpmath intervals, 60 bits).  Every inequality is a sum of terms coef * phi(x); on a short interval each phi is enclosed by monotonicity:
powers of x are increasing; omega is increasing.  Adaptive bisection.  Region I (lam <= 1.02): the exact quotient F(x)/(x-1)^2 is shown to be > 1/2 on the range."""
import json
import sys
from mpmath import iv, mpf, mp

iv.prec = 60; mp.prec = 60
D = json.load(open("p8_n4_certificates.json")); n = 4; PS = D["p"]
I = iv.mpf


def gam2(k):
    """Gamma(k/2) as an interval"""
    return iv.gamma(I(k) / 2)


def cp(p):
    f = I(1)
    for j in range(1, n + 1): f = f * j / (p + j)                                    # p! n!/(n+p)!
    return I(n + p) / n * gam2(1) * gam2(n + p) / (gam2(p + 1) * gam2(n)) * f * iv.exp(iv.log(I(n + 1) / 2) * p / 2)


CP = {p: cp(p) for p in PS}
M = I(3) * iv.pi / 8 * 4 / iv.sqrt(I(10))                                              # kappa_4/kappa_3 = 3 pi/8


def hull(f, x):
    """enclosure of an increasing function on the interval x"""
    return I([f(I(x.a)).a, f(I(x.b)).b])


class Cell:
    def __init__(s, la, lb):
        s.la, s.lb = I(la), I(lb); s.r = I(iv.sqrt(s.la / 2).a); s.R = I(iv.sqrt(s.lb * 5 / 2).b)
        o = lambda x: iv.sqrt(s.r) * (iv.sqrt(x * (x + s.r)) - s.r * iv.log((iv.sqrt(x) + iv.sqrt(x + s.r)) / iv.sqrt(s.r))); s.o1 = o(I(1)); s.o = o

    def om(s, x): return hull(s.o, x) - s.o1

    def H(s, j, x):
        if j == 0: return (x ** 6 - s.lb * x ** 4) / s.R ** 2
        if j == 1: return (s.la * x ** 4 - x ** 6) / s.R ** 2
        p = PS[j - 2]
        if p > 2: return x ** 4 * ((x / s.R) ** p - CP[p] * iv.exp(iv.log(s.lb) * p / 2) / s.R ** p)
        return x ** 4 * (CP[p] * iv.exp(iv.log(s.la) * p / 2) / s.R ** p - (x / s.R) ** p)

    def check(s, f, c):
        """f(x) <= c[0] + c[1](x^3-1) + sum c[j+2] H_j(x)"""
        assert min(c[2:]) >= 0
        return positive(lambda x: I(c[0]) + I(c[1]) * (x ** 3 - 1) + sum((I(e) * s.H(j, x) for j, e in enumerate(c[2:]) if e > 0), I(0)) - f(x), s.r.a, s.R.b)


CNT = [0]


def positive(g, a, b):
    st = [(mpf(a), mpf(b))]
    while st:
        u, v = st.pop(); CNT[0] += 1
        if g(I([u, v])).a > 0: continue
        if v - u < mpf(2) ** -22: return False
        w = (u + v) / 2; st += [(u, w), (w, v)]
    return True


def bounds(s, par, cert):
    c, k1, cq, k2 = [I(t) for t in par]
    U = lambda x: (x ** 3 - 1) ** 2 / 25 + (I(1) / 9 - I(1) / 25) * (x ** 3 - 1 - cq * (x ** 6 - 1) - k2) ** 2
    assert s.check(lambda x: x ** 4 - 1, cert[0]) and s.check(U, cert[1]) and s.check(lambda x: -s.om(x), cert[2])
    N1 = 1 + I(cert[0][0]); am = I(min((M * N1 / iv.sqrt(s.la)).b, M.b)); CJ = sum(j * am ** (j - 1) for j in range(1, 5)) / 4
    top = I((I(3) / 4 * iv.log(N1) + CJ * cert[1][0]).b); return U, I(CJ.b), I((top / (iv.exp(top) - 1)).a), I(cert[2][0]), c, k1


def region_one():
    """F/(x-1)^2 = cl (24 (S^2 - Bw W) - 16 (S - c P6)^2) - CJ (P3^2/25 + (16/225) (P3 - c' P6)^2) - (3x^2+2x+1)/4,
    S = (om(x)-om(1))/(x-1) = mean of om', P3 = x^2+x+1, P6 = (x^6-1)/(x-1), W = (om'(1)(x^3-1)/3 - om)/(x-1)^2 = half a mean value of 2 om'(1) s - om''(s)"""
    e = D["region1"]; s = Cell(1.0, e["l1"]); _, CJ, cl, Bw, c, _ = bounds(s, e["par"], e["cert"]); cq = I(e["par"][2]); r = s.r
    d1 = lambda x: iv.sqrt(r * x / (r + x)); d2 = lambda x: d1(x) * r / (2 * x * (r + x)); w1 = d1(I(1)); low = [None]

    def g(x):
        J = I([min(x.a, 1), max(x.b, 1)]); S = hull(d1, J)
        if x.a > 1.02 or x.b < 0.98:
            T = s.om(x) / (x - 1); S = I([max(S.a, T.a), min(S.b, T.b)])
        P3 = x ** 2 + x + 1; P6 = sum((x ** k for k in range(6)), I(0)); W = (2 * w1 * J - I([d2(I(J.b)).a, d2(I(J.a)).b])) / 2
        return cl * (24 * (S ** 2 - Bw * W) - 16 * (S - c * P6) ** 2) - CJ * (P3 ** 2 / 25 + I(16) / 225 * (P3 - cq * P6) ** 2) - (3 * x ** 2 + 2 * x + 1) / 4 - I(1) / 2
    assert positive(g, s.r.a, s.R.b)
    print("region I verified: lam in [1, %s], F(x) >= (x-1)^2/2 on the range" % e["l1"])


def main():
    region_one()
    if len(sys.argv) > 1: return
    for e in D["cells"]:
        s = Cell(e["la"], e["lb"]); U, CJ, cl, Bw, c, k1 = bounds(s, e["par"], e["cert"])
        F = lambda x: cl * (24 * (s.om(x) ** 2 + Bw * s.om(x)) - 16 * (s.om(x) - c * (x ** 6 - 1) - k1) ** 2) - CJ * U(x) - (3 * (x ** 4 - 1) - 4 * (x ** 3 - 1)) / 4
        assert e["cert"][3][0] < 0 and s.check(lambda x: -F(x), e["cert"][3]), e["la"]
    for e in D["nolaw"]:
        assert Cell(e[0], e[1]).check(lambda x: I(0), [-1.0] + e[2:]), e[0]
    L = sorted([(e["la"], e["lb"]) for e in D["cells"]] + [(e[0], e[1]) for e in D["nolaw"]])
    assert L[0][0] == 1.02 and L[-1][1] == 2.0 and all(L[i][1] == L[i + 1][0] for i in range(len(L) - 1))
    print("all %d cells and %d empty cells verified, lam in [1.02, 2]; %d intervals" % (len(D["cells"]), len(D["nolaw"]), CNT[0]))


if __name__ == "__main__":
    main()
