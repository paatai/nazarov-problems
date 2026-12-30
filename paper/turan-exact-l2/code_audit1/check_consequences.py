# Curated by Paata Ivanisvili
# Paper audit 1 of turan-exact-l2: (1.9) with complex frequencies at all points of I, the estimate of Tijdeman's type in
# Section 1.6, Corollary 1.4 (c), and the formula of Remark 3.1 for n = 3 and complex lam_j (quadrature over the simplex).
# Evidence only. Run time: about 7 minutes (the last test).
import random
from mpmath import mp, mpf, mpc, matrix, exp, legendre, lu_solve, quad, sqrt, asinh, pi
mp.dps = 50
random.seed(99)

def ker(z, a, b):
    return b - a if abs(z) < mpf(10) ** (-40) else (exp(z * b) - exp(z * a)) / z

def poly_mul(a, b):
    r = [mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

print("Theorem 1.3, (1.9): all x in a grid of I, complex frequencies on both sides")
mx = mpf(0)
for trial in range(120):
    n = random.randint(1, 5)
    B = random.choice([0, 0.5, 2, 6])
    L = [mpc(random.uniform(-12, 12), random.uniform(-B, B)) for _ in range(n)]
    Bm = max(abs(mp.im(l)) for l in L)
    I0, I1 = mpf(0), mpf(1)
    J0 = mpf(random.uniform(0, 0.8)); J1 = J0 + mpf(random.uniform(0.05, 1)) * (1 - J0)
    r = 1 / (J1 - J0)
    S = sum((2 * k + 1) * legendre(k, 2 * r - 1) ** 2 for k in range(n))
    G = matrix(n, n)
    for j in range(n):
        for k in range(n):
            G[j, k] = ker(1j * L[k] - 1j * mp.conj(L[j]), J0, J1)
    for g in range(0, 21):
        x = mpf(g) / 20
        v = matrix([exp(1j * l * x) for l in L])
        c = lu_solve(G, matrix([mp.conj(exp(1j * l * x)) for l in L]))
        K = mp.re(sum(v[j] * c[j] for j in range(n)))
        mx = max(mx, K / (exp(2 * Bm) * S / (J1 - J0)))
print("   max ratio:", mp.nstr(mx, 8))

print("Tijdeman with 4 and 2(n-1), disjoint intervals")
mx = mpf(0)
for trial in range(150):
    n = random.randint(1, 5)
    A = random.uniform(-3, 3)
    MU = [mpc(A + random.choice([0, random.uniform(0, 3)]), random.uniform(-10, 10)) for _ in range(n)]
    al = mpf(random.uniform(0, 3)); de = mpf(random.uniform(0.1, 2)); be = al - de - mpf(random.choice([0, random.uniform(0, 2)]))
    G1 = matrix(n, n); G2 = matrix(n, n)
    for j in range(n):
        for k in range(n):
            z = MU[k] + mp.conj(MU[j])
            G1[j, k] = ker(z, be, be + de); G2[j, k] = ker(z, al, al + de)
    # largest generalized eigenvalue by the power method on G2^{-1} G1
    v = matrix([mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)])
    lam = mpf(0)
    for it in range(60):
        w = lu_solve(G2, G1 * v); nr = sqrt(sum(abs(w[i]) ** 2 for i in range(n)))
        v = w / nr; lam = nr
    bound = (4 * (al - be + de) / de) ** (2 * (n - 1)) * exp(2 * (al - be + de) * abs(A))
    mx = max(mx, lam / bound)
print("   max ratio:", mp.nstr(mx, 8))

print("Corollary 1.4(c): L2 form n^2 e^{2(n-1)eta} >= kappa_n(a,a+1); 2T_{n-1}(1+2a) >= e^{(n-1)eta}")
ok = True
for n in range(1, 12):
    for a in [mpf(x) for x in (1e-6, 1e-3, .05, .5, 1, 3, 50)]:
        eta = 2 * asinh(sqrt(a))
        kap = sum((2 * k + 1) * legendre(k, 1 + 2 * a) ** 2 for k in range(n))
        ok &= kap <= n ** 2 * exp(2 * (n - 1) * eta) * (1 + mpf(10) ** (-30))
        T = mp.cosh((n - 1) * mp.acosh(1 + 2 * a))
        ok &= exp((n - 1) * eta) <= 2 * T * (1 + mpf(10) ** (-30))
        ok &= eta <= 2 * sqrt(a)
print("   ", ok)

print("Remark 3.1: Sh = prod(D + i lam_j)(e w), n = 3: transform against E F(m_theta) at two points s")
mp.dps = 20
b = mpf(1); lam = [mpc(1.3, -0.2), mpc(-2, 0), mpc(0.4, -1)]
# h: polynomial of degree 4 on (0,1) with moments c, 0, 0
import sympy as sp
t = sp.symbols('t')
a0, a1, a2 = sp.symbols('a0 a1 a2')
hh = a0 + a1 * t + a2 * t ** 2 + 3 * t ** 3 - 2 * t ** 4
sol = sp.solve([sp.integrate(hh, (t, 0, 1)) - 1, sp.integrate(hh * t, (t, 0, 1)), sp.integrate(hh * t ** 2, (t, 0, 1))], [a0, a1, a2])
hh = sp.expand(hh.subs(sol))
u = sp.symbols('u')
w = sp.expand(-t ** 2 / 2 + sp.integrate(hh.subs(t, u) * (t - u) ** 2 / 2, (u, 0, t)))
print("   w(1), w'(1), w''(1):", [sp.simplify(sp.diff(w, t, k).subs(t, 1)) for k in range(3)])
wf = [sp.lambdify(t, sp.diff(w, t, k), 'mpmath') for k in range(4)]
hf = sp.lambdify(t, hh, 'mpmath')
def simplex3(f):
    return quad(lambda x: quad(lambda y: 2 * (1 - x) * f((x, y * (1 - x), (1 - y) * (1 - x))), [0, 1]), [0, 1])
def ed(k, tt):  # k-th derivative of e(t)
    return simplex3(lambda th: (-1j * sum(th[j] * lam[j] for j in range(3))) ** k * exp(-1j * tt * sum(th[j] * lam[j] for j in range(3))))
co = [1]
for l in lam:
    co = [(co[i] if i < len(co) else 0) * 1j * l + (co[i - 1] if i > 0 else 0) for i in range(len(co) + 1)]
from numpy.polynomial.legendre import leggauss
xs, ws = leggauss(24)
xs = [(mpf(float(x)) + 1) / 2 for x in xs]; ws = [mpf(float(q)) / 2 for q in ws]
Sh = []
mp.dps = 16
for x in xs:
    E = [ed(k, x) for k in range(4)]
    W = [wf[k](x) for k in range(4)]
    ew = [sum(mp.binomial(m, i) * E[i] * W[m - i] for i in range(m + 1)) for m in range(4)]
    Sh.append(sum(co[m] * ew[m] for m in range(4)))
F = lambda z: quad(lambda x: hf(x) * exp(1j * x * z), [0, 1])
for s in (mpc(0.7, 1.1), mpc(-2, 0.4)):
    lhs = sum(ws[i] * Sh[i] * exp(1j * xs[i] * s) for i in range(len(xs)))
    rhs = simplex3(lambda th: F(1 / sum(th[j] / (s - lam[j]) for j in range(3))))
    print("   s =", mp.nstr(s, 4), " difference", mp.nstr(abs(lhs - rhs), 4))
n1 = sum(ws[i] * abs(Sh[i]) ** 2 for i in range(len(xs))); n2 = quad(lambda x: hf(x) ** 2, [0, 1])
print("   ||Sh||^2/||h||^2 =", mp.nstr(n1 / n2, 8))
for l in lam:
    print("   int Sh e^{i lam t} =", mp.nstr(sum(ws[i] * Sh[i] * exp(1j * l * xs[i]) for i in range(len(xs))), 10))
