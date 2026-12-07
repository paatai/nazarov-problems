"""Checks of the transplantation T_n used in the blind proof of Q1 (evidence only).

T_n(zeta^j) := zeta^j * 2F1(-n, n+1; 1+j; x),  x = |zeta|^2/(1+|zeta|^2),
zeta = tan(theta/2) e^{i phi} (stereographic coordinate from the south pole).

(a) zeta^j 2F1(...) == j! * Ferrers P_n^{-j}(cos theta) e^{i j phi}   (DLMF 14.3.1)
(b) symbolic: U = zeta^j 2F1(...) solves Lap_zeta U + 4 n(n+1) U/(1+|zeta|^2)^2 = 0
    (= spherical eigen-equation in conformal coordinates), small n, all 0<=j<=n
(c) T_n g(zeta) = g(zeta) + int_0^1 g(t zeta) K_n(x,t) dt for a random polynomial g of
    degree n, with the integral taken along the straight path and along a bent path
    (path independence: the integrand is a polynomial in t).
(d) |K_n(x,t)| <= sum_m (lam x)^m |1-t|^{m-1}/(m!(m-1)!)  (spot check)
"""
import random
import mpmath as mp
import sympy as sp

mp.mp.dps = 40
random.seed(1)


def F(n, j, x):
    return mp.hyp2f1(-n, n + 1, 1 + j, x)


def K(n, x, t):
    s = mp.mpf(0)
    for m in range(1, n + 1):
        s += mp.rf(-n, m) * mp.rf(n + 1, m) * x**m * (1 - t)**(m - 1) / (mp.factorial(m) * mp.factorial(m - 1))
    return s


def Kbound(n, x, t):
    lam = n * (n + 1)
    return sum((lam * x)**m * abs(1 - t)**(m - 1) / (mp.factorial(m) * mp.factorial(m - 1)) for m in range(1, n + 1))


def check_a():
    worst = 0
    for n in (3, 12, 40):
        for _ in range(20):
            th = mp.mpf(random.uniform(0.01, 3.0))
            ph = mp.mpf(random.uniform(0, 6.28))
            zeta = mp.tan(th / 2) * mp.expj(ph)
            x = abs(zeta)**2 / (1 + abs(zeta)**2)
            for j in range(0, n + 1):
                lhs = zeta**j * F(n, j, x)
                rhs = mp.factorial(j) * mp.legenp(n, -j, mp.cos(th), type=2) * mp.expj(j * ph)
                scale = max(abs(lhs), abs(rhs), mp.mpf(10)**-30)
                worst = max(worst, abs(lhs - rhs) / scale)
    print("(a) max relative error zeta^j 2F1 vs j! P_n^{-j} e^{ij phi}:", mp.nstr(worst, 5))


def check_b(nmax=6):
    a, b = sp.symbols('a b', real=True)
    r2 = a**2 + b**2
    x = r2 / (1 + r2)
    ok = True
    for n in range(1, nmax + 1):
        lam = n * (n + 1)
        for j in range(0, n + 1):
            Fj = sum(sp.rf(-n, m) * sp.rf(n + 1, m) * x**m / (sp.rf(1 + j, m) * sp.factorial(m)) for m in range(0, n + 1))
            U = sp.expand((a + sp.I * b)**j) * Fj
            expr = sp.diff(U, a, 2) + sp.diff(U, b, 2) + 4 * lam * U / (1 + r2)**2
            if sp.simplify(sp.together(expr)) != 0:
                ok = False
                print("   FAIL n=%d j=%d" % (n, j))
        # also j = n+1 is NOT a global harmonic: 2F1(-n,n+1;n+2;1) != 0
    print("(b) symbolic eigen-equation for all 0<=j<=n<=%d:" % nmax, "OK" if ok else "FAIL")
    n = 4
    print("    2F1(-n,n+1;1+j;1) for n=4, j=0..6 (zero iff 1<=j<=n):",
          [sp.nsimplify(sp.hyper([-n, n + 1], [1 + j], 1).rewrite(sp.gamma).simplify()) for j in range(0, 7)])


def check_c():
    worst = 0
    for n in (5, 15, 30):
        coeffs = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n + 1)]
        g = lambda z: mp.polyval(coeffs[::-1], z)
        for _ in range(5):
            zeta = mp.mpc(random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3))
            x = abs(zeta)**2 / (1 + abs(zeta)**2)
            direct = sum(coeffs[j] * zeta**j * F(n, j, x) for j in range(n + 1))
            integrand = lambda t: g(t * zeta) * K(n, x, t)
            straight = g(zeta) + mp.quad(integrand, [0, 1])
            # bent path 0 -> 0.5+1.3i -> 1 (complex t), allowed since integrand is entire in t
            bent = g(zeta) + mp.quad(integrand, [0, mp.mpc(0.5, 1.3), 1])
            worst = max(worst, abs(direct - straight) / abs(direct), abs(direct - bent) / abs(direct))
    print("(c) max rel. error of integral formula (straight and bent paths):", mp.nstr(worst, 5))


def check_d():
    worst = 0
    for n in (10, 100, 400):
        c = mp.mpf('2.4')
        for _ in range(20):
            x = mp.sin(c / (2 * n))**2 * random.random()
            t = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
            if abs(t) > 1:
                continue
            worst = max(worst, abs(K(n, x, t)) / Kbound(n, x, t))
    print("(d) max |K_n| / bound (must be <= 1):", mp.nstr(worst, 5))


if __name__ == "__main__":
    check_a()
    check_b()
    check_c()
    check_d()
