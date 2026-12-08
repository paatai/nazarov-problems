"""Independent spot checks for paper audit 1 (single-threaded).

Run: python3 audit1_checks.py > audit1_checks_output.txt
"""
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 40
random.seed(20261208)


def P(n, x):
    return mp.legendre(n, x)


_coef_cache = {}


def _legendre_coeffs(n):
    if n not in _coef_cache:
        xs = sp.Symbol('x')
        c = sp.Poly(sp.legendre(n, xs), xs).all_coeffs()[::-1]
        _coef_cache[n] = [mp.mpf(sp.Rational(a).p) / mp.mpf(sp.Rational(a).q) for a in c]
    return _coef_cache[n]


def dP(n, j, x):
    """j-th derivative of the Legendre polynomial P_n at x (exact via coefficients)."""
    tot = mp.mpf(0)
    for k, a in enumerate(_legendre_coeffs(n)):
        if k >= j:
            tot += a * mp.ff(k, j) * x ** (k - j)
    return tot


def F(n, j, xi):
    return mp.hyp2f1(-n, n + 1, 1 + j, xi)


def point_from_z(z):
    q = abs(z) ** 2
    return (2 * z.real / (1 + q), 2 * z.imag / (1 + q), (1 - q) / (1 + q))


def T(n, coeffs, z):
    """T_n[p](z) from Definition 3.1; coeffs[j] = p_j, coeffs[0] real."""
    q = abs(z) ** 2
    xi = q / (1 + q)
    x3 = (1 - q) / (1 + q)
    val = mp.re(coeffs[0]) * P(n, x3)
    s = mp.mpc(0)
    for j in range(1, len(coeffs)):
        s += coeffs[j] * z ** j * F(n, j, xi)
    return val + 2 * mp.re(s)


print("1. Lemma 3.3 closed form: max relative error over random samples")
worst = mp.mpf(0)
for _ in range(60):
    n = random.randint(1, 30)
    j = random.randint(0, n)
    z = mp.mpc(random.uniform(-3, 3), random.uniform(-3, 3))
    x1, x2, x3 = point_from_z(z)
    lhs = z ** j * F(n, j, abs(z) ** 2 / (1 + abs(z) ** 2))
    rhs = mp.factorial(j) * mp.factorial(n - j) / mp.factorial(n + j) * dP(n, j, x3) * mp.mpc(x1, x2) ** j
    err = abs(lhs - rhs) / max(abs(rhs), mp.mpf(10) ** -30)
    worst = max(worst, err)
print("   max rel error =", mp.nstr(worst, 3))

print("2. Lemma 3.5 integral formula along a bent path (two segments): max abs error")
worst = mp.mpf(0)
for _ in range(12):
    n = random.randint(1, 15)
    m = random.randint(1, n)
    coeffs = [mp.mpf(random.uniform(-2, 2))] + [mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(m)]
    z = mp.mpc(random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5))
    q = abs(z) ** 2
    zb = mp.conj(z)
    x3 = (1 - q) / (1 + q)

    def Rprime(t):
        arg = (1 - q + 2 * t * zb) / (1 + q)
        return dP(n, 1, arg) * 2 * zb / (1 + q)

    def p(t):
        return sum(coeffs[j] * t ** j for j in range(len(coeffs)))

    mid = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))
    integ = mp.quad(lambda s: Rprime(s * mid) * p(s * mid) * mid, [0, 1])
    integ += mp.quad(lambda s: Rprime(mid + s * (z - mid)) * p(mid + s * (z - mid)) * (z - mid), [0, 1])
    rhs = 2 * mp.re(p(z)) - coeffs[0] * P(n, x3) - 2 * mp.re(integ)
    worst = max(worst, abs(T(n, coeffs, z) - rhs))
print("   max abs error =", mp.nstr(worst, 3))

print("3. Remark 3.9: Riemann function solves (1+zw)^2 G_zw + n(n+1) G = 0, equals 1 on characteristics")
z, w, z0, w0, t = sp.symbols('z w z0 w0 t')
for n in range(1, 6):
    G = sp.legendre(n, 1 - 2 * (z - z0) * (w - w0) / ((1 + z * w) * (1 + z0 * w0)))
    res = sp.simplify(sp.together((1 + z * w) ** 2 * sp.diff(G, z, w) + n * (n + 1) * G))
    char = (sp.simplify(G.subs(z, z0)), sp.simplify(G.subs(w, w0)))
    zz = sp.Symbol('zz')
    zc = sp.Symbol('zc')
    Rz = sp.legendre(n, (1 - zz * zc + 2 * t * zc) / (1 + zz * zc))
    Rcal = G.subs({z: t, w: 0, z0: zz, w0: zc})
    print(f"   n={n}: residual = {res}, on characteristics = {char}, R_z(t) - Rcal(t,0;z,zbar) = {sp.simplify(Rz - Rcal)}")

print("4. Proposition B(ii): theta_{n,1} < j01/(n+1/2) for n = 1..400 (min margin)")
j01 = mp.besseljzero(0, 1)
minmargin = None
for n in range(1, 401):
    a = mp.cos(j01 / (n + mp.mpf(1) / 2))
    b = mp.mpf(1)
    assert P(n, a) < 0 < P(n, b) or n == 1
    th = mp.acos(mp.findroot(lambda x: P(n, x), (a, b), solver='anderson'))
    margin = j01 / (n + mp.mpf(1) / 2) - th
    if minmargin is None or margin < minmargin[0]:
        minmargin = (margin, n)
print("   min of j01/(n+1/2) - theta_{n,1} =", mp.nstr(minmargin[0], 5), "at n =", minmargin[1], "(positive)")

print("5. Remark 6.1: ratio(-P_n, B(north, s)) = (cos th1 - cos s)/(1 - cos s) at s = 1.01 th1")
for n in (20, 50, 200):
    a = mp.cos(j01 / (n + mp.mpf(1) / 2))
    th1 = mp.acos(mp.findroot(lambda x: P(n, x), (a, mp.mpf(1)), solver='anderson'))
    s = mp.mpf('1.01') * th1
    print(f"   n={n}: theta_n1*sqrt(lam) = {mp.nstr(th1*mp.sqrt(n*(n+1)),6)}, ratio = {mp.nstr((mp.cos(th1)-mp.cos(s))/(1-mp.cos(s)),5)}")

print("6. Constants")
print("   pi^(3/2) 2^(-3/2) =", mp.nstr(mp.pi ** 1.5 / 2 ** 1.5, 6), "(< 1.97);  pi^(3/2)/4 =", mp.nstr(mp.pi ** 1.5 / 4, 6), "(< 1.4)")
print("   Theorem A: 8*1.01*2 =", 8 * 1.01 * 2, "(<= 17);  Theorem A': 2*1.01*1.25 =", 2 * 1.01 * 1.25, "(<= 3)")
ok = all(17 * mp.log(n * (n + 1)) <= 35 * mp.log(n) for n in range(8, 5000))
ok2 = all(3 * mp.log(n * (n + 1)) <= 7 * mp.log(n) for n in range(4, 5000))
print("   17 log(lam_n) <= 35 log n for 8 <= n < 5000:", ok, ";  3 log(lam_n) <= 7 log n for 4 <= n < 5000:", ok2)
print("   e^8 =", mp.nstr(mp.e ** 8, 6), " (log n > 8 needed for rho = log(n)/8 > 1)")

print("7. Lemma 5.3 sanity: u = P_n(cos th) - P_n(<y,x>)/P_n(<y,north>), ratio on B(north, r) as r -> 0")
n = 12
yv = (mp.sin(mp.mpf('0.7')), 0, mp.cos(mp.mpf('0.7')))
Py = P(n, yv[2])
for r in (mp.mpf('0.2'), mp.mpf('0.05'), mp.mpf('0.005')):
    pos = 0
    tot = mp.mpf(0)
    K = 120
    for a in range(K):
        th = r * (a + mp.mpf(1) / 2) / K
        wgt = mp.sin(th)
        for b in range(2 * K):
            ph = 2 * mp.pi * (b + mp.mpf(1) / 2) / (2 * K)
            x = (mp.sin(th) * mp.cos(ph), mp.sin(th) * mp.sin(ph), mp.cos(th))
            u = P(n, x[2]) - P(n, yv[0] * x[0] + yv[2] * x[2]) / Py
            tot += wgt
            if u > 0:
                pos += wgt
    print(f"   r={mp.nstr(r,3)}: ratio ~ {mp.nstr(pos/tot,4)}")
