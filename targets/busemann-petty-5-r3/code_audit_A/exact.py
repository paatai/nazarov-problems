# Curated by Paata Ivanisvili
# Audit of constructor_A.md: exact checks (own code). Section numbers are those of the report.
import sympy as sp
from fractions import Fraction as F
t, s = sp.symbols('t s', positive=True)                      # s = sqrt(n+2), t0 = 1/s, n = s^2-2
n = s**2 - 2; t0 = 1/s; b = 1 + 2*t0; a4 = -1/(2*t0*(1 + t0)**2)
p = sp.expand(t - a4*(t - t0)**2*(1 - t)*(t + b)); P = sp.Poly(p, t)
c = [sp.simplify(P.coeff_monomial(t**k)) for k in range(5)]
print('2.1: coefficients of t and t^3:', c[1], c[3])
p0 = sp.simplify(c[0] + c[2]/n + 3*c[4]/(n*(n + 2)))
print('2.1: p0 - (2+(n-1)sqrt(n+2))/(n(n+1)) =', sp.simplify(p0 - (2 + (n - 1)*s)/(n*(n + 1))), '; g_2 =', sp.nsimplify(sp.simplify((n/2*p0).subs(s, 2))), '; g_3 =', sp.simplify((n/2*p0).subs(s, sp.sqrt(5))))
g0, g2, g4 = t0/2 - t0**3/(2*(1 + t0)**2), 1/(2*t0) + t0/(1 + t0)**2, 1/(2*t0*(1 + t0)**2)
print('2.1: difference to the polynomial (4.4)-(4.5) of Koenig and Tomczak-Jaegermann:', [sp.simplify(x) for x in (c[0] - g0, c[2] - g2, c[4] + g4)])
lam = sp.symbols('lam'); print('3.2:', sp.expand((lam - sp.Rational(3, 8))*(lam + sp.Rational(5, 16)) - (lam**2 - lam/16 - sp.Rational(15, 128))), ' value at -1/2:', sp.Rational(1, 4) + sp.Rational(1, 32) - sp.Rational(15, 128))
# 2.4: extremal profiles, own derivation
x, T, L = sp.symbols('x T L', positive=True)
N = sp.integrate(sp.expand(x**2*(1 - T*x)**2), (x, 0, 1))
D = sp.expand(sp.integrate(x**2, (x, 0, 1 - L)) + sp.integrate(sp.expand((L - x)**2*(1 - L + x)**2), (x, 0, L))/L**2)
D = sp.expand(sp.simplify(D).subs(L, (3*T - T**2)/2)); q1 = sp.expand(1 - T + T**2/3); q2 = sp.expand(1 - 2*((3*T - T**2)/2)/3)
rep = sp.Rational(1, 3) - T + sp.Rational(35, 24)*T**2 - sp.Rational(6, 5)*T**3 + sp.Rational(23, 40)*T**4 - sp.Rational(3, 20)*T**5 + T**6/60
print('2.4: N, D as in the report:', sp.simplify(N - (sp.Rational(1, 3) - T/2 + T**2/5)) == 0, sp.simplify(D - rep) == 0, ' same integral of k^2:', sp.simplify(q1 - q2) == 0)
W = sp.Rational(1649, 1000)*rep - N
roots = [r for r in sp.Poly(W, T).nroots(n=20) if abs(sp.im(r)) < 1e-15 and 0 <= sp.re(r) <= 1]
g = (1 + sp.sqrt(5))/4; tau1 = sp.solve(sp.Eq(q1, 1/(2*g)), T); tau1 = min(tau1, key=lambda z: sp.N(z))
print('2.4: tau_1 =', sp.N(tau1, 12), ' zeros of 1.649 D - N in [0,1]:', roots, ' sqrt(N/D) at tau_1 =', sp.N(sp.sqrt((N/rep).subs(T, tau1)), 10))
print('     sup of sqrt(N/D) on [0,1] (no bound for C needed):', max(float(sp.sqrt((N/rep).subs(T, sp.Rational(k, 400)))) for k in range(1, 401)))
# 3: constants in rational arithmetic
om = F(1285, 1000); eta = (om**3 - 1)/(om**3 + 1); th = F(15, 128) + F(63, 64)*eta**2/(20 - 14*eta**2)
print('3: eta^2 = %.6f, theta = %.6f, 4*omega*theta*3/2 = %.6f' % (eta**2, th, 6*om*th), ' eta^2<0.1292:', eta**2 < F(1292, 10000), ' theta<0.12418:', th < F(12418, 100000), ' <0.958:', 6*om*th < F(958, 1000))
P0 = [F(1)]
for k in range(2, 400, 2): P0.append(P0[-1]*F(-(k - 1), k))
print('3.2: P_k(0), k = 4..398 even, in [-5/16,3/8]:', all(F(-5, 16) <= v <= F(3, 8) for v in P0[2:]), P0[1:4] == [F(-1, 2), F(3, 8), F(-5, 16)])
