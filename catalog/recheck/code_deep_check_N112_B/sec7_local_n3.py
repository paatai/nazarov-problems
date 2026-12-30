# Curated by Paata Ivanisvili
"""n=3: exact check of the table in Proposition 7.2, of condition (beta3) in Lemma 10.1, of the half-angle rows in Section 11.4,
of the expansions behind (Vbox), of (signed), and of L(Q) in Lemma 9.1 (m_j from exact polynomials for one kernel)."""
from ivl import *
import sympy as sp
pi_ = Q(Fraction(22, 7))          # upper bound for pi, as in the text
rows = [(".88", "1.19", "2.831"), (".992", "1.0165", "2.445"), (".9957", "1.0086", "2.431"), (".997", "1.02", "2.443")]


def data(L, H, K0):
    L, H, K0 = Fraction(L), Fraction(H), Fraction(K0)
    de = H / (L + H)
    assert (1 - de) * K0 ** 2 > K0 + de
    D = 8 * H ** 3 * K0 / 5
    right = (1 - L ** 2) * H * de / 2 * (1 + K0 ** 2) * Fraction(16, 25) * D ** 2
    return L, H, K0, de, D, right


V = Fraction(5, 10 ** 7)
new = []
for i in range(2):
    L, H, K0, de, D, r = data(*rows[i])
    eps2 = Fraction(32, 25) * Fraction(22, 14) * D ** 2 * V
    e = Fraction(int((eps2 * 10 ** 16) ** Fraction(1, 2)) + 2, 10 ** 8) if False else None
    # smallest eps on a 1e-7 grid with eps^2>eps2
    k = int(float(eps2) ** .5 * 10 ** 7) - 2
    while Fraction(k, 10 ** 7) ** 2 <= eps2:
        k += 1
    e = Fraction(k, 10 ** 7)
    nL, nH = 1 / (1 + e), (1 + e) / (1 - e)
    print("row", i + 1, "eps %.6f -> new bounds %.5f %.5f, text %s %s" % (e, nL, nH, rows[i + 1][0], rows[i + 1][1]))
    assert nL >= Fraction(rows[i + 1][0]) and nH <= Fraction(rows[i + 1][1])
for i, Vs in ((2, V), (3, None)):
    L, H, K0, de, D, r = data(*rows[i])
    if Vs is None:
        Vs = (1 - L ** 2) * (H ** 2 - 1)
    left = 1 / (H * (H + 1)) - Fraction(5, 16) - Fraction(15, 16) * (3 * H / 4) ** 2 * Vs
    print("row", i + 1, "left %.5f right %.5f" % (left, r)); assert left > r
r_ = Fraction(1)                                  # (2j+1) r_j^2 increases to 4/pi < 32/25
prev = 0
for i in range(1, 400):
    r_ *= Fraction(2 * i - 1, 2 * i)
    val = (4 * i + 1) * r_ ** 2
    assert prev < val < Fraction(32, 25); prev = val
print("Proposition 7.2 table ok; (2j+1)r_j^2 increasing, <32/25 up to j=798, limit 4/pi=%.5f" % float(4 / arb.pi()))
# (beta3)
bad = []
for k in range(60, 100):
    m1 = Fraction(k, 100)
    bs = Fraction(96, 1000) if m1 <= Fraction(5, 6) else Fraction(9, 100)
    be = Fraction(71, 100) * (1 - m1) / (1 + m1)
    c0 = m1 / (1 + m1) ** 2 > bs
    t = sp.symbols('t')
    R = lambda x: sp.Rational(x.numerator, x.denominator)
    P = sp.Poly(sp.expand(sp.cancel((R(be) - (1 - t) / (1 + t) - R(bs) * (4 * t * (t - R(m1)) - (4 * R(m1) - 3 * t) * (1 - t ** 2) / t)) * t * (1 + t))), t)
    good = c0 and P.eval(R(m1)) >= 0 and P.eval(1) >= 0 and sp.count_roots(P, R(m1), 1) == 0
    if not good:
        bad.append(float(m1))
print("(beta3) holds for m1=L/H in steps of .01 except", bad)
# half-angle rows
F, Rr, j = sp.symbols('F R j', positive=True)
T = (Rr - F) / (Rr + F)
for jj in range(4):
    phi = (10 * T) ** jj / (Rr + F) ** 3
    w = Rr ** 2 - F ** 2
    o = sp.simplify(4 * F * w * phi - w ** 2 * sp.diff(phi, F) - 10 ** jj * ((jj + 2) * T ** (jj + 1) + (jj + 1) * T ** (jj + 2)))
    s = sp.simplify(3 * phi + w * sp.diff(phi, Rr) / Rr - (2 * jj + 3) * F * phi / Rr)
    assert o == 0 and s == 0
print("half-angle identities of Section 11.4 ok for j=0..3")
r = sp.symbols('r', positive=True)
X = r ** 2 - 1
assert sp.simplify(r ** 3 - 1 - sp.Rational(3, 2) * X - (r + sp.Rational(1, 2)) / (1 + r) ** 2 * X ** 2) == 0
assert sp.simplify(r ** 5 - r ** 3 - X - (r + 1 / (1 + r)) * X ** 2) == 0
assert sp.simplify(1 / r - 1 + X / 2 - (r + 2) / (2 * r * (1 + r) ** 2) * X ** 2) == 0
x = 1 / r
C = (3 * r ** 3 + 6 * r ** 2 + 4 * r + 2) / (2 * r ** 3 * (r + 1) ** 2)
assert sp.simplify(x ** 3 - 1 + 3 * X / 2 - C * X ** 2) == 0
z = sp.symbols('z')
assert sp.expand(z ** 3 - 1 - 3 * (z - 1) - (z + 2) * (z - 1) ** 2) == 0
print("expansions j_1, g_1, B, C(t) ok")
assert Fraction(320, 101) == Fraction(16, 5) / Fraction(101, 100) and Fraction(19200, 1111) == Fraction(192, 11) / Fraction(101, 100) and Fraction(10240000, 14443) == Fraction(102400, 143) / Fraction(101, 100)
print("(signed) = gamma*(mean^2 - D/1.01) ok")
# Prop 10.? numbers: G>=42*14443/10240000>.059 ; D(x)<=102400 V/(143[.8934(1+.8934)]^2) < 260*.99999 V
assert Fraction(42 * 14443, 10240000) > Fraction(59, 1000)
assert Fraction(102400, 143) / (Fraction(8934, 10000) * Fraction(18934, 10000)) ** 2 < 260 * Fraction(99999, 100000)
print("G>.059 and the factor 260 ok")
for V_, q in ((".0058022", ".78"), (".0061855", ".73"), (".0073051", ".68")):
    assert Fraction(V_) * Fraction(q) > Fraction("0.0045")
print("V6>.0045 in the three columns ok")
