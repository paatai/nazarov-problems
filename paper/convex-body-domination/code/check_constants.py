"""Numerical checks of the explicit constants in Section 4 of main.tex.

Single-threaded, standard library only. Run: python3 check_constants.py

Checks:
  * rho_3, the bounds 4.27, 3.11 + 2.77/(sigma-1) and 4.07 sqrt(n) of Proposition 4.7;
  * the final constants of Theorems 1.6 and 1.7 (n/8.54, 0.049 n, sqrt(n)/8.2, 0.051 sqrt(n));
  * c_H = 4G/pi^2 and the boundary bound 1 + (zeta(2)+zeta(3))/(16 pi) < 1.06 of Lemma 4.9;
  * Lemma 4.9 itself for small N, computing <H W, V> exactly from closed-form interval integrals;
  * the Gaussian constant: c_m^{-1} <= sqrt(pi m / 2) (Lemma 2.4(2)).
"""

import math


def catalan(terms=200000):
    return sum((-1) ** i / (2 * i + 1) ** 2 for i in range(terms))


def zeta(s, terms=200000):
    tail = 1.0 / ((s - 1) * terms ** (s - 1))
    return sum(1.0 / k ** s for k in range(1, terms)) + tail


def rho(L):
    return 0.75 + 2.0 ** (-L - 1) + 1.0 / (2 * (2 ** L - 1))


def G_int(t):
    """Antiderivative used for double integrals of 1/(x-y) over rectangles."""
    if t == 0:
        return 0.0
    return t * math.log(abs(t)) - t


def rect(a, b, c, d):
    """Principal value of the integral of 1/(x-y) over x in [a,b], y in [c,d]."""
    return G_int(b - c) - G_int(a - c) - G_int(b - d) + G_int(a - d)


W_PIECES = [(0.0, 0.25, 1.0), (0.5, 0.75, -1.0)]
V_PIECES = [(0.25, 0.5, 1.0), (0.75, 1.0, -1.0)]


def kappa(j):
    """kappa(j) = int (Hw)(x) v(x-j) dx with H u(x) = p.v. (1/pi) int u(y)/(x-y) dy."""
    total = 0.0
    for (c, d, sw) in W_PIECES:
        for (a, b, sv) in V_PIECES:
            total += sw * sv * rect(a + j, b + j, c, d)
    return total / math.pi


def main():
    ok = True

    def check(name, cond, value):
        nonlocal ok
        ok = ok and cond
        print(f"{'OK ' if cond else 'FAIL'} {name}: {value}")

    r3 = rho(3)
    check("rho_3 < 0.884", r3 < 0.884, r3)
    a = 1 + 1 / math.log(2)
    check("1 + 1/ln 2 <= 2.44270", a <= 2.44270, a)

    int11 = r3 + 0.25 * (2 + a) + 2 * (r3 + 0.25) / 1.0
    check("int m_{1,1} <= 4.27", int11 <= 4.27, int11)
    base = r3 + 0.5 * (2 + a)
    coef = 2 * (r3 + 0.5)
    check("int m_{r,s} <= 3.11 + 2.77/(sigma-1)", base <= 3.11 and coef <= 2.77, (base, coef))
    an = math.sqrt(0.75 * r3)
    pw = 3 * an + 0.75 + 0.25 * (1 + a)
    check("int m^pw <= 4.07 sqrt(n) (coefficients)", 3 * an + 0.75 + 0.25 * (1 + a) <= 4.07, pw)

    G = catalan()
    cH = 4 * G / math.pi ** 2
    check("c_H = 4G/pi^2 >= 0.3712", cH >= 0.3712, cH)
    bnd = 1 + (zeta(2) + zeta(3)) / (16 * math.pi)
    check("boundary bound < 1.06", bnd < 1.06, bnd)
    check("c_H n - 1.06/7 >= 0.37 n - 0.16 (n=1)", cH - 1.06 / 7 >= 0.37 - 0.16, cH - 1.06 / 7)

    for n in [1, 2, 3, 5, 10, 100, 10 ** 6]:
        kH = 0.37 - 0.16 / n
        c1 = kH * n / 4.27 >= 0.049 * n
        c2 = kH * math.sqrt(n) / 4.07 >= 0.051 * math.sqrt(n)
        check(f"H constants, n={n}", c1 and c2 and kH >= 0.21, (kH * n / 4.27, kH * math.sqrt(n) / 4.07))
    check("S constants", 0.5 / 4.27 >= 1 / 8.54 - 1e-12 and 0.5 / 4.07 >= 1 / 8.2, (0.5 / 4.27, 0.5 / 4.07))

    s = sum(kappa(j) for j in range(-4000, 4001))
    check("sum_j kappa(j) close to c_H", abs(s - cH) < 1e-6, (s, cH))
    worst = max(max(abs(kappa(j)), abs(kappa(-j))) * 32 * math.pi * (j - 1) ** 3 for j in range(2, 200))
    check("|kappa(j)| <= 1/(32 pi (|j|-1)^3) for 2 <= |j| < 200", worst <= 1.0, worst)
    check("|kappa(+-1)| <= 1/2", max(abs(kappa(1)), abs(kappa(-1))) <= 0.5, (kappa(1), kappa(-1)))

    kap = {j: kappa(j) for j in range(-300, 301)}
    for N in [1, 2, 4, 8, 16, 64, 256]:
        val = sum(kap[b - a] for a in range(N) for b in range(N))
        check(f"|<HW,V> - N c_H| <= 1.06, N={N}", abs(val - N * cH) <= 1.06, val - N * cH)

    for m in [1, 2, 3, 10, 100, 1000]:
        cm = math.exp(math.lgamma(m / 2) - math.lgamma((m + 1) / 2)) / math.sqrt(math.pi)
        check(f"c_m^(-1) <= sqrt(pi m/2), m={m}", 1 / cm <= math.sqrt(math.pi * m / 2) + 1e-12,
              (1 / cm, math.sqrt(math.pi * m / 2)))

    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")


if __name__ == "__main__":
    main()
