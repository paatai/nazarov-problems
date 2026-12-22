# Curated by Paata Ivanisvili
# Independent exact check of the positivity in Lemma 4.3 (symbolic, with Sturm sequences instead of
# Bernstein coefficients), and of the statements around it.  Nothing is taken from code/kdv_certificate.py.
import sympy as sp

t, s, u, p, c = sp.symbols('tau s u p c', real=True)
S = sp.Rational(1, 10) * (-11 + 18*t + 19*t**2 - 5*t**3)
G = sp.expand((1 - t**2) * S)

# gamma(u,p) = s^7 G(tau) with u = s^2 tau, p = s^3 (1-tau^2): derivatives by the chain rule (Jacobian),
# not by Euler's identity as in the paper
g = s**7 * G
U, P = s**2 * t, s**3 * (1 - t**2)
Jac = sp.Matrix([[sp.diff(U, s), sp.diff(U, t)], [sp.diff(P, s), sp.diff(P, t)]])
grad = sp.Matrix([[sp.diff(g, s), sp.diff(g, t)]]) * Jac.inv()
gu, gp = [sp.simplify(e) for e in grad]
Gp = sp.diff(G, t)
print("det of the Jacobian:", sp.factor(Jac.det()))
print("gamma_p = s^4 (7G-2tG')/(3+t^2):", sp.simplify(gp - s**4 * (7*G - 2*t*Gp) / (3 + t**2)) == 0)
print("gamma_u = s^5 (G'+2t gamma_p/s^4):", sp.simplify(gu - s**5 * (Gp + 2*t*(7*G - 2*t*Gp) / (3 + t**2))) == 0)
f0 = sp.Rational(5, 4) * U**4 - 5 * U * P**2 + gu * P - gp**2 / 4
R = sp.expand(sp.simplify(400 * (3 + t**2)**2 * f0 / s**8))
paper = -25*t**10 + 90*t**9 + 1449*t**8 - 1866*t**7 + 4711*t**6 - 4150*t**5 - 2774*t**4 + 3618*t**3 + 360*t**2 - 1020*t + 551
print("R equals (4.3) of the paper:", sp.expand(R - paper) == 0)
Q = sp.Poly(R, t)
print("number of real zeros of R in [-1,1] (Sturm):", Q.count_roots(-1, 1), "; R(0) =", R.subs(t, 0))
dQ = sp.Poly(sp.diff(R, t), t)
crit = [r for r in dQ.real_roots() if -1 <= r.evalf(30) <= 1]
vals = [sp.N(R.subs(t, r), 12) for r in crit] + [R.subs(t, -1), R.subs(t, 1)]
print("critical values and end values of R on [-1,1]:", vals, " minimum:", min(vals))
# Bernstein coefficients, again with own formula: P(a+(b-a)x) = sum_j B_j C(n,j) x^j (1-x)^(n-j)
x = sp.symbols('x')
for a, b in ((-1, 0), (0, 1)):
    n = 10
    q = sp.Poly(sp.expand(R.subs(t, a + (b - a) * x)), x)
    B = [sum(sp.binomial(j, i) * q.coeff_monomial(x**i) / sp.binomial(n, i) for i in range(j + 1)) for j in range(n + 1)]
    back = sp.expand(sum(B[j] * sp.binomial(n, j) * x**j * (1 - x)**(n - j) for j in range(n + 1)))
    print("[%d,%d]: Bernstein form reproduces R: %s, smallest coefficient %s = %.4f" % (a, b, sp.expand(back - q.as_expr()) == 0, min(B), float(min(B))))
# KdV density: (1/2)u''^2 + (5/4)u^2 u'' + (5/8)u^4 with u = -2V equals 2(V''^2+10 V V'^2+5V^4) up to a derivative
X, tm = sp.symbols('X t')
V = sp.Function('V')(X)
w = -2 * V
d1 = w.diff(X, 2)**2 / 2 + sp.Rational(5, 4) * w**2 * w.diff(X, 2) + sp.Rational(5, 8) * w**4
d2 = 2 * (V.diff(X, 2)**2 + 10 * V * V.diff(X)**2 + 5 * V**4)
print("difference of the densities is d/dx(10 V^2 V')*(-1):", sp.simplify(sp.expand(d1 - d2 + sp.diff(10 * V**2 * V.diff(X), X))) == 0)
Vt = 6 * V * V.diff(X) - V.diff(X, 3)
D = V.diff(X, 2)**2 + 10 * V * V.diff(X)**2 + 5 * V**4
Dt = sum(sp.diff(D, V.diff(X, k)) * sp.diff(Vt, X, k) if k else sp.diff(D, V) * Vt for k in range(3))
flux_test = sp.expand(Dt.doit())
# Euler operator of the time derivative must vanish iff it is a total x-derivative
E = sum((-1)**k * sp.diff(sp.diff(flux_test, V.diff(X, k)) if k else sp.diff(flux_test, V), X, k) for k in range(0, 6))
print("conserved for V_t = 6VV_x-V_xxx (Euler operator of D_t is 0):", sp.simplify(sp.expand(E.doit())) == 0)
