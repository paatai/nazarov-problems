# Curated by Paata Ivanisvili
# Exact rational check of all exponent identities used in constructor_A.md
# (Lemma 3, Prop. 2, 3, 4, 5, Sections 6, 7, 7.8). No floating point.
from fractions import Fraction as F
import itertools

def check(name, lhs, rhs, bad):
    if lhs != rhs:
        bad.append((name, lhs, rhs))

def run(m, p):
    bad = []
    r = m*p; rp = r/(r-1); pp = p/(p-1)
    # (2.2), 2.4
    check("r-1 = r/r'", r-1, r/rp, bad)
    check("r' = 1+1/(r-1)", rp, 1+1/(r-1), bad)
    # Lemma 3
    if p >= rp:
        k = rp/p
        assert 0 < k <= 1
        check("L3a x", k/rp, 1/p, bad); check("L3a y", k/r+1-k, 1/pp, bad)
    else:
        k = r/pp
        assert 0 < k < 1
        check("L3b y", k/r, 1/pp, bad); check("L3b x", k/rp+1-k, 1/p, bad)
    # Prop 2
    th = 1/(m*p+1)
    check("P2 (1-th)/r", (1-th)/r, th, bad)
    check("P2 (iii)", 1/p+th/pp, th*(m+1), bad)
    # Prop 3a
    a = 1/(m*(p-1)+1); t = 1-a
    check("P3a b", a*r+(m-1)*t, m, bad)
    check("P3a aR", -t/((r-1)*rp)+t/r, 0, bad)
    check("P3a sum", a+t/rp+t/r, 1, bad)
    check("P3a w(G)", t*(1/pp+1/r), 1/pp, bad)
    check("P3a char", a/pp, 1/(m*p+pp), bad)
    check("P3a norm", (p-1)*a, 1/(m-1+pp), bad)
    # Prop 3b, first and second bound
    if p >= 2:
        s = 2/(r+2); t = r/(r+2)
        check("P3b1 b", m*s+(m-1)*t+t, m, bad)
        check("P3b1 a", -t/((r-1)*rp)+t/r, 0, bad)
        check("P3b1 pt", s/2+t/rp+t/r+t/r, 1, bad)
        check("P3b1 int", s/p+t/rp+t/r+s/pp, 1, bad)
        check("P3b1 S3", (t/r)*(pp/s), pp/2, bad)
        check("P3b1 K", t/r, 1/(r+2), bad)
        s = F(2, m+1); t = F(m, m+1)
        check("P3b2 b", m*s+(m-1)*t, m, bad)
        check("P3b2 pt", s/2+t/rp+t/r, 1, bad)
        check("P3b2 last", 1-s/p-t/rp, 1/((m+1)*pp), bad)
        check("P3b2 S3", (t/r)*(m+1)*pp, pp/p, bad)
        check("P3b2 N", s+t, 1+F(1, m+1), bad)
        assert pp/2 <= 1 and pp/p <= 1
        assert 2*m*p-2 >= m*p+2
    # Prop 4c: m_sigma <= C N^{1/m} m_sigma^{1/(2m)}
    check("P4c", F(1, m)/(1-F(1, 2*m)), F(2, 2*m-1), bad)
    # Prop 5
    k1 = p/(m*p+p-1)
    assert 0 < k1 < 1
    check("P5 N", (1+F(1, m))*(1-k1)+k1/(m*p), 1, bad)
    check("P5 K", k1/p, 1/(m*p+p-1), bad)
    assert 2*m*p-2 > m*p+p-1
    check("gamma1", max(1/(m*p+p-1), 1/(m*p+1)), 1/(m*p+min(1, p-1)), bad)
    # Section 6: powers of J; delta = J^{-2r'}
    d = -2*rp
    check("6.3 sigma(B)", 1/(r-1)-d/2, (r+1)/(r-1), bad)
    check("6.2 case 2", -d*(r-1)/2, r, bad)
    check("6.3 <f>", -1/r+((r+1)/(r-1))/rp, 1, bad)
    check("6.4 d1", -1+m*p+1, m*p, bad)
    check("6.4 alpha", (m-1)+m/r+1-1/p, m, bad)
    check("6.4 eps", -1+(1+1/r)*m*p, m*p, bad)
    # Section 7
    s = max(F(2), pp)
    chi = 1/s
    check("7.1 K", 1+m*p*chi, chi*(m*p+s), bad)
    check("7.1 main p>=2" if p >= 2 else "7.1 main p<2",
          (F(1, 2) if p >= 2 else 1/p)+chi, 1, bad)
    check("7.1 A", 1+m*chi, chi*(s+m), bad)
    check("7.1 T", 1+(m-1)*chi, chi*(s+m-1), bad)
    check("7.10", (1+1/(r-1)), rp, bad)
    # Section 7.8 (p <= 2)
    if p <= 2:
        check("7.8 K", r-1+p/2, (2*m*p+p-2)/2, bad)
        check("7.8 A", (r+p/2)/p, m+F(1, 2), bad)
        check("7.8 AL", (r-1)/p, m-1/p, bad)
        check("7.8 k-exponent bg", (r-1)-(p-F(1, m))-(m-1)*p, -(1-F(1, m)), bad)
        check("7.8 J bg", (r-1)+p/2-p+F(1, m)+1-F(1, m), r-p/2, bad)
        check("7.8 main", (r-1)+p/2+1-p/2, r, bad)
        # upper and lower bounds of Claim 4 are ordered correctly
        lo = max(1/(m*p+pp), 1/(2*m*p+p-2)); up = max(1/(m*p+pp), 1/(2*m*p-2))
        assert lo <= up
        if m*p >= 2+pp: assert lo == up == 1/(m*p+pp)
    # example exponents never exceed the upper bounds
    assert 1/(m*p+1) <= 1/(m*p+min(1, p-1))
    if p >= 2:
        assert 1/(m*p+2) == max(1/(m*p+2), F(1)/(2*m*p-2))
    # norm powers: upper bound of Claim 4(b) versus (T1), p>=2
    assert F(1, 2*m-1) <= F(1, m+1)
    return bad

tot = 0
for m in range(2, 9):
    for num, den in itertools.product(range(101, 1000, 7), (100,)):
        p = F(num, den)
        b = run(m, p); tot += 1
        if b: print(m, p, b); raise SystemExit("FAILED")
    for p in (F(2), F(3, 2), F(4, 3), F(3), F(m+1, m), F(10**6+1, 10**6), F(50)):
        b = run(m, p); tot += 1
        if b: print(m, p, b); raise SystemExit("FAILED")
print("all exponent identities hold for", tot, "pairs (m,p)")
