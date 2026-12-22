# Curated by Paata Ivanisvili
"""Paper audit 1: symbolic checks (exact) of the identities in Sections 2-8 of main.tex.
Every line prints "ok" or "FAILS"."""
import sympy as sp

def ok(name, cond):
    print("ok   " if cond else "FAILS", name)

x, k, ka, eta, y, z, al, mu, t, a, q = sp.symbols("x k kappa eta y z alpha mu t a q", positive=True)
Q = sp.symbols("Q", positive=True)

# Lemma 2.1(d): fundamental forms of the radial graph, checked for an explicit surface in R^3 (n = 2)
th, ph = sp.symbols("theta phi", real=True)
f = sp.Rational(1, 5) * sp.sin(th) * sp.cos(ph) + sp.Rational(1, 7) * sp.cos(th) ** 3 + sp.Rational(1, 9) * sp.sin(th) ** 2 * sp.sin(2 * ph)
e0 = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
X = sp.exp(f) * e0
Xt, Xp = X.diff(th), X.diff(ph)
sub = {th: sp.Rational(9, 10), ph: sp.Rational(4, 5)}
num = lambda M: sp.Matrix(M).subs(sub).evalf(40)
nn = num(Xt.cross(Xp)); area = sp.sqrt(nn.dot(nn)); nn = nn / area
if nn.dot(num(e0)) < 0: nn = -nn
I1 = sp.Matrix([[num(Xt).dot(num(Xt)), num(Xt).dot(num(Xp))], [num(Xt).dot(num(Xp)), num(Xp).dot(num(Xp))]])
II = -sp.Matrix([[num(X.diff(th, 2)).dot(nn), num(X.diff(th, ph)).dot(nn)], [num(X.diff(th, ph)).dot(nn), num(X.diff(ph, 2)).dot(nn)]])
gauss = II.det() / I1.det()
s = sp.sin(th)
ft, fp = f.diff(th), f.diff(ph) / s                                   # orthonormal frame
H11 = f.diff(th, 2); H12 = f.diff(th, ph) / s - sp.cos(th) / s ** 2 * f.diff(ph); H22 = f.diff(ph, 2) / s ** 2 + sp.cos(th) / s * f.diff(th)
B = sp.Matrix([[1 + ft ** 2 - H11, ft * fp - H12], [ft * fp - H12, 1 + fp ** 2 - H22]])
xx = ft ** 2 + fp ** 2
pred = (B.det() * sp.exp(-2 * f) * (1 + xx) ** (-2)).subs(sub).evalf(40)
ok("Lemma 2.1(d): Gauss curvature = det B rho^-n (1+x)^-(n+2)/2 (n=2, sample point)", abs(gauss - pred) < 1e-30)
ok("Lemma 2.1(c): area element rho^n sqrt(1+x)", abs(area / s.subs(sub).evalf(40) - (sp.exp(2 * f) * sp.sqrt(1 + xx)).subs(sub).evalf(40)) < 1e-30)

# Lemma 2.3: maximum of n + x - n q (1+x)^((n+1)/n)
for n in range(2, 8):
    X0 = ((n + 1) * q) ** (-n)
    val = n - 1 + X0 - n * q * X0 * (((n + 1) * q) ** -1)
    ok("Lemma 2.3 maximum, n=%d" % n, sp.simplify(val - (n - 1 + q ** (-n) / sp.Integer(n + 1) ** (n + 1))) == 0)

# Lemma 5.1: Z, exact
for n in range(2, 8):
    m = 1 / (1 + eta * k); b = 2 / (1 + ka); aa = 2 * ka / (1 + ka); al1 = 2 * k / (1 + k); qq = 1 - eta
    W = 1 + sp.Rational(n + 1, n) * ka * x - qq * aa / 2 * (1 + sp.Rational(n + 1, n) * x)
    c1 = sp.simplify((1 + ka) * W - (1 + eta * ka + sp.Rational(n + 1, n) * ka * (ka + eta) * x)) == 0
    g = Q * al1 + (2 - al1) ** (n + 1) / (2 - qq * al1) ** n
    c2 = sp.simplify(g - 2 / (1 + k) * (Q * k + m ** n)) == 0
    # lower bound with t^(n/2) >= 1 + n/2 kappa^2 x inserted (T stands for this number)
    T = 1 + sp.Rational(n, 2) * ka ** 2 * x; tt = 1 + ka ** 2 * x; de = ka - k
    Z = (1 + ka) / (1 + k) * (Q - m ** n) * T - Q + (n + 1) * m ** n * tt - n * m ** (n + 1) * (1 + eta * ka + sp.Rational(n + 1, n) * ka * (ka + eta) * x)
    Z2 = (Q - m ** n) / (1 + k) * (de + sp.Rational(n, 2) * (1 + ka) * ka ** 2 * x) - m ** (n + 1) * eta * (n * de + (n + 1) * ka * (1 - k * ka) * x)
    c3 = sp.simplify(Z - Z2) == 0
    s1 = eta * (1 + k) / (1 - eta); M = sum((1 + s1) ** j for j in range(1, n + 1))
    c4 = sp.simplify(((1 - eta) ** (-n) - m ** n) / ((1 + k) * m ** (n + 1) * eta) - M) == 0
    P = (M - n) * k * (1 + ka) / ka + M * ka * (1 + ka) + sp.Rational(2 * (n + 1), n) * k * ka
    MM = sp.symbols("MM")
    P1 = (MM - n) * k * (1 + ka) / ka + MM * ka * (1 + ka) + sp.Rational(2 * (n + 1), n) * k * ka
    lhs = (MM - n) * sp.Rational(n, 2) * k * (1 + ka) * x + x * (sp.Rational(n, 2) * MM * (1 + ka) * ka ** 2 - (n + 1) * ka * (1 - k * ka))
    c5 = sp.expand(sp.simplify(lhs - sp.Rational(n, 2) * ka * x * (P1 - sp.Rational(2 * (n + 1), n)))) == 0
    ok("Lemma 5.1, n=%d: (1+kappa)W, g, Z, M, last step: %s" % (n, [c1, c2, c3, c4, c5]), all([c1, c2, c3, c4, c5]))
ok("Lemma 5.1: a/alpha", sp.simplify(ka * (1 + k) / (k * (1 + ka)) - 1 - (ka - k) / (k * (1 + ka))) == 0)

# Lemma 5.2, Case 1
w = sp.Rational(3, 8) * (1 - k ** 2)
chi = lambda u: w * (1 + u) / u + (2 + w / k) * u * (1 + u) + 3 * k * u
ok("Case 1: 8k(chi(k)-3)", sp.expand(sp.simplify(8 * k * (chi(k) - 3) - (3 * k - 1) * (-k ** 3 + 11 * k ** 2 + 9 * k - 3))) == 0)
ok("Case 1: lower bound of chi'", sp.simplify(-w / k ** 2 + (2 + w / k) * (1 + 2 * k) + 3 * k - (2 + 7 * k + 2 * w - w * (1 - k) / k ** 2)) == 0)
ok("Case 1: w(1-k)/k^2 = 2 at k=1/3", (w * (1 - k) / k ** 2).subs(k, sp.Rational(1, 3)) == 2)

# Section 6.2
qb = 1 - eta; b = 2 / (1 + ka); aa = 2 * ka / (1 + ka)
W = 1 + ka * x - qb * aa / 2 * (1 + sp.Rational(3, 2) * x)
ok("(6.2): difference", sp.simplify(eta * (1 + 2 * ka ** 2 * x) + qb * b / 2 * (1 + sp.Rational(3, 2) * ka ** 2 * x) - W - ka * x / 2 * (4 * eta * ka + 1 - 3 * eta)) == 0)
A = 2 * z / (1 + z)
ok("change of variable z", sp.simplify((2 - A) ** 4 / (2 - (1 - eta) * A) ** 2 - 4 / ((1 + z) ** 2 * (1 + eta * z) ** 2)) == 0)
ok("(3+2y)/(1+y)^2", sp.simplify(((1 + y) ** -2 - 1 + 2 * y) / y ** 2 - (3 + 2 * y) / (1 + y) ** 2) == 0)
P = (1 - eta) ** -2 + (1 + eta) ** -2 - 1 + 2 * eta
ok("(6.3)", sp.simplify(4 * (P - eta ** 2) / (P + 1 + 2 * eta) - 2 - 2 * eta ** 2 * (2 - eta ** 2) * (1 + eta ** 2) / (1 + eta ** 2 + 2 * eta * (1 - eta ** 2) ** 2)) == 0)
R_ = sp.Rational
pol = (2 - eta ** 2) * (1 + eta ** 2) - (R_(1526, 1000) - R_(1041, 1000) * eta) * (1 + eta ** 2 + 2 * eta * (1 - eta ** 2) ** 2)
print("     polynomial:", [float(c) for c in sp.Poly(sp.expand(pol), eta).all_coeffs()[::-1]])
ok("coefficient 3.38", R_(7145, 1000) - R_(5164, 1000) * R_(55, 100) - R_(3052, 1000) * R_(55, 100) ** 2 >= R_(338, 100))
cub = R_(474, 1000) - R_(2011, 1000) * eta + R_(1556, 1000) * eta ** 2 + R_(338, 100) * eta ** 3
ok("cubic has no positive root (Sturm)", sp.Poly(cub, eta).count_roots(0, None) == 0)

# Lemma 6.2
b = 2 - a; w1 = 1 - q * a / 2; kk = a / b; w2 = (kk - R_(3, 4) * q * a) / kk ** 2
J = (2 - 3 * q) * (1 - a) - q * a ** 2 / 4
ok("Lemma 6.2: a(w2-w1) = J", sp.simplify(a * (w2 - w1) - J) == 0)
ok("Lemma 6.2: T_mu", sp.simplify(b ** 4 / 4 * (3 / mu ** 2 - 2 * w1 / mu ** 3) - b ** 4 * (3 * mu - 2 + q * a) / (4 * mu ** 3)) == 0)

# Section 7: second order expansions, general n, p
n, p, F, e, m_ = sp.symbols("n p F e m", positive=True)
ser = sp.series(sp.exp(-n * F) + (2 - sp.exp(-p * F)) ** (n / p), F, 0, 3).removeO()
ok("Section 7: rho_K^n+rho_L^n = 2 + n(n-p)F^2 + ...", sp.simplify(sp.expand(ser) - 2 - n * (n - p) * F ** 2) == 0)
ok("Section 7: (2n-(n+1)q)/(2-q)", sp.simplify((2 * n - (n + 1) * q) / (2 - q) - (n + 1 - 2 / (2 - q))) == 0)
Af = 2 - b * (1 + kk ** 2 * x) ** (-p / 2)
W = 1 + (1 + p) / n * kk * x - q * a / 2 * (1 + (n + 1) / n * x)
Phi = Q * Af ** (n / p) + b ** (n + n / p) * (1 + kk ** 2 * x) ** ((n + 2) / 2) * (2 * W) ** (-n)
d = Phi.diff(x).subs(x, 0).subs(a, 1)
ok("Section 7: d Phi/dx at a=1, x=0", sp.simplify(d - (n * Q / 2 + (2 - q) ** (-n) * ((n + 2) / 2 - (2 * (1 + p) - (n + 1) * q) / (2 - q)))) == 0)
