# Curated by Paata Ivanisvili
"""Hostile audit A: exact symbolic checks of Lemmas 1, 2, 4 and of Step 3 of constructor_A.md."""
import sympy as sp
def ok(name, c): print("ok   " if c else "FAILS", name)
p, th, b, e, C, x, t = sp.symbols("phi theta b epsilon C x t", positive=True)
w = sp.Function("w")(p); X = sp.Function("X")(p)
# Lemma 1
Y = sp.sin(p) * (1 + w) ** sp.Rational(1, 3); s = 1 + w + sp.tan(p) * w.diff(p) / 3; R = s * (1 + w) ** sp.Rational(-2, 3)
ok("Lemma 1: Y' = R cos", sp.simplify(Y.diff(p) - R * sp.cos(p)) == 0)
h = X * sp.cos(p) + Y * sp.sin(p); sub = {X.diff(p): -R * sp.sin(p)}
h1 = h.diff(p).subs(sub); ok("Lemma 1: h' = -X sin + Y cos", sp.simplify(h1 - (-X * sp.sin(p) + Y * sp.cos(p))) == 0)
h2 = (-X * sp.sin(p) + Y * sp.cos(p)).diff(p).subs(sub); ok("Lemma 1: h + h'' = R", sp.simplify(h + h2 - R) == 0)
ok("Lemma 1: h + h' cot = (1+w)^(1/3)", sp.simplify(h + h1 * sp.cot(p) - (1 + w) ** sp.Rational(1, 3)) == 0)
ok("Lemma 1: density R (1+w)^(2/3) = s", sp.simplify(R * (1 + w) ** sp.Rational(2, 3) - s) == 0)
# Lemma 2
sl, al, be, y = sp.symbols("s alpha beta y", positive=True); H = -sl * (al + be) / 2
ok("Lemma 2: int (s x+h) = 0 and int (s x+h)^2 = y^2 l/3 for s(beta-alpha)=2y", sp.simplify(sp.integrate(sl * x + H, (x, al, be))) == 0 and sp.simplify((sp.integrate((sl * x + H) ** 2, (x, al, be)) - y ** 2 * (be - al) / 3).subs(y, sl * (be - al) / 2)) == 0)
# Lemma 4: expansion of the map, order by order (series in epsilon)
r2 = (1 - e ** 2) ** 2; S = sp.symbols("S", positive=True)                          # S = sin theta, c = cos theta
c = sp.symbols("c", positive=True)
T = S / c
first = sp.series(2 * S / sp.sqrt(c ** 2 - 2 * e ** 2 + e ** 4), e, 0, 4).removeO()
d1, d2 = sp.symbols("d1 d2"); sec2 = 1 / c ** 2
tanser = lambda a1, a2: T + e * a1 * sec2 + e ** 2 * (a2 * sec2 + a1 ** 2 * sec2 * T)      # tan(theta + e a1 + e^2 a2)
eq = sp.expand(sp.series(first - tanser(b, 0) - tanser(d1, d2), e, 0, 3).removeO())
D1 = sp.solve(eq.coeff(e, 1), d1)[0]; D2 = sp.simplify(sp.solve(eq.coeff(e, 2).subs(d1, D1), d2)[0])
ok("Lemma 4: delta = -e b + 2 e^2 (1-b^2) tan", sp.simplify(D1 + b) == 0 and sp.simplify(D2 - 2 * (1 - b ** 2) * T) == 0)
G = 2 * c / S - S / c                                                               # g''/g', g = sin^3
t1, t2 = 2 * D1, 2 * D2 - G * D1 ** 2
X1, X2 = t1, sp.simplify(D2 - t2)
ok("Lemma 4: field X", sp.simplify(X1 + 2 * b) == 0 and sp.simplify(X2 - (b ** 2 * (2 * c / S + S / c) - 2 * S / c)) == 0 and sp.simplify(D1 - t1 - b) == 0)
FI = (b ** 2 * sp.sin(th) ** 2 - 2 * (1 + sp.cos(th) ** 2)) / sp.cos(th); back = {S: sp.sin(th), c: sp.cos(th)}
ok("Lemma 4: first integral", sp.simplify(X1 * FI.diff(th) + X2.subs(back) * FI.diff(b)) == 0)
# Step 3
B = sp.Function("beta")(th); g = sp.sin(th) ** 3; g1, g2 = g.diff(th), g.diff(th, 2); ww = B * g1 / g
gam = sp.simplify((B * (g * ww).diff(th) - g2 * B ** 2 / 2) / g1)
ok("Step 3: gamma", sp.simplify((gam - (B * B.diff(th) + B ** 2 * (sp.cos(th) / sp.sin(th) - sp.sin(th) / sp.cos(th) / 2))).rewrite(sp.cos)) == 0 or all(abs((gam - (B * B.diff(th) + B ** 2 * (sp.cot(th) - sp.tan(th) / 2))).subs(B, sp.exp(th) * sp.sin(3 * th)).doit().subs(th, v).evalf(30)) < 1e-25 for v in (sp.Rational(1, 3), sp.Rational(4, 5), sp.Rational(6, 5))))
sec = 1 / sp.cos(th); I2 = 2 * sec ** 2 * (gam + sp.tan(th) * B ** 2)
ok("Step 3: first integrand (with dy = cos)", sp.simplify(I2 * sp.cos(th) - ((sec * B ** 2).diff(th) + 2 * B ** 2 / sp.sin(th))) == 0)
ok("Step 3: second integrand is exact", sp.simplify(I2 * sp.cos(th) * sp.sin(th) ** 2 - (sp.sin(th) ** 2 * sec * B ** 2).diff(th)) == 0)
q = sp.sqrt(c ** 2 - 2 * e ** 2 + e ** 4); r1 = sp.series(2 * q, e, 0, 4).removeO(); r3 = sp.series(2 * r2 * q - sp.Rational(2, 3) * q ** 3, e, 0, 4).removeO()
ok("Step 3: right sides", sp.simplify(r1 - (2 * c - 2 * e ** 2 / c)) == 0 and sp.simplify(r3 - (2 * c - sp.Rational(2, 3) * c ** 3 - 2 * e ** 2 * (c + 1 / c))) == 0)
bC2 = (C * c + 2 * (1 + c ** 2)) / (1 - c ** 2)
ok("Step 3: F_2^0 = -C", sp.simplify(-(1 - c ** 2) / c * bC2 + 2 * c + 2 / c + C) == 0)
ok("Step 3: F_1^0 = 0 for beta = b_0 on the whole interval", sp.simplify((2 - bC2.subs(C, 0)) / c + 4 * c / (1 - c ** 2)) == 0 and sp.simplify((-sp.cos(th) / sp.sin(th) ** 2).diff(th) - (1 + sp.cos(th) ** 2) / sp.sin(th) ** 3) == 0)
