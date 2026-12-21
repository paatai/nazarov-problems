"""Hostile audit A, check (c): the time integral J(rho) = int_0^1 det(Sigma_t)^(-1/2) dt versus Lemma 5.4', and V_n of section 7.

Independent of code_A/time_integral.py: eigenvalues of S come from the closed-form 2x2 block S_2 and tau (validated against the
monomial basis in two_point_monomial.py and against the ambient formulas at 40 digits in sigma2_scan.py); J is computed by
adaptive quadrature after the substitution eps = sqrt(1-t^2) on [1/2, 1), with breakpoints at sqrt(sigma_1), sqrt(sigma_2).
Prints max J / (C1_m sigma_2^{-(m-1)/2}) over a rho grid, rho^{m-1} J near 0, and
V_n = n^{-m/2} iint |K| J dV dV = 2 |S^m| |S^{m-1}| int_0^{pi sqrt(n)/2} |cos(rho/sqrt n)|^n J(rho) (sqrt(n) sin(rho/sqrt n))^{m-1} drho.
Run: nice -n 10 python3 time_integral_check.py > time_integral_check_output.txt
"""
import math
import numpy as np
from scipy import integrate, special
import mpmath as mp

mp.mp.dps = 80


def spec(n, m, rho):
    rho = mp.mpf(rho)
    if n == 'BF':
        k = mp.e ** (-rho ** 2 / 2); k1 = -rho * k; k2 = (rho ** 2 - 1) * k; qt = k
    else:
        th = mp.mpf(rho) / mp.sqrt(n)
        c, s = mp.cos(th), mp.sin(th)
        k = c ** n; k1 = -mp.sqrt(n) * s * c ** (n - 1); k2 = (n - 1) * s ** 2 * c ** (n - 2) - c ** n; qt = c ** (n - 1)
    a = 1 - k * k - k1 * k1; b = -k1 * (k + k2); d = 1 - k1 * k1 - k2 * k2
    tr, det = a + d, a * d - b * b
    disc = mp.sqrt((a - d) ** 2 + 4 * b * b)
    sp = (tr + disc) / 2
    sm = det / sp
    tau = 1 - qt * qt
    return sorted([float(sm), float(sp)] + [float(tau)] * (m - 1))


def J(sig):
    sig = np.array(sig)
    f_t = lambda t: np.prod(1 - t * t + t * t * sig) ** -0.5
    I1 = integrate.quad(f_t, 0, 0.5, epsabs=0, epsrel=1e-10, limit=200)[0]

    def f_e(e):
        t = math.sqrt(1 - e * e)
        return np.prod(e * e + t * t * sig) ** -0.5 * e / t
    pts = sorted({min(math.sqrt(max(s, 1e-300)), 0.8) for s in sig[:2]})
    edges = [0.0] + [p for p in pts if 0 < p < math.sqrt(3) / 2] + [math.sqrt(3) / 2]
    I2 = sum(integrate.quad(f_e, edges[i], edges[i + 1], epsabs=0, epsrel=1e-10, limit=400)[0] for i in range(len(edges) - 1))
    return I1 + I2


def C1(m):
    Im = math.sqrt(math.pi) * math.gamma((m - 1) / 2) / (2 * math.gamma(m / 2))
    return 0.5 * (4 / 3) ** ((m + 1) / 2) + 2 ** m * Im


def area(k):  # |S^k|
    return 2 * math.pi ** ((k + 1) / 2) / math.gamma((k + 1) / 2)


def main():
    print("(1) J(rho) / [C1_m sigma_2^{-(m-1)/2}] (Lemma 5.4' claims <= 1) and rho^{m-1} J(rho) as rho -> 0")
    for m in (2, 3, 4, 6):
        for n in (3, 10, 1000, 'BF'):
            half = math.pi * math.sqrt(n) / 2 if n != 'BF' else 12.0
            grid = np.concatenate([np.geomspace(1e-3, 0.5, 25), np.linspace(0.5, half, 60)])
            worst, small = 0.0, []
            for rho in grid:
                sg = spec(n, m, rho)
                j = J(sg)
                worst = max(worst, j / (C1(m) * sg[1] ** (-(m - 1) / 2)))
                if rho in grid[:3]:
                    small.append(rho ** (m - 1) * j)
            print(f"   m={m} n={str(n):>4}: max ratio = {worst:.3f};  rho^(m-1) J at rho=1e-3, 1.3e-3, 1.7e-3: {np.round(small, 4)}")

    print("(2) V_n = n^{-m/2} iint |K| J dV dV")
    for m in (2, 3):
        out = []
        for n in (3, 10, 100, 'BF'):
            if n == 'BF':
                f = lambda r: math.exp(-r * r / 2) * J(spec('BF', m, r)) * r ** (m - 1)
                upper = 14.0
            else:
                f = lambda r, n=n: abs(math.cos(r / math.sqrt(n))) ** n * J(spec(n, m, r)) * (math.sqrt(n) * math.sin(r / math.sqrt(n))) ** (m - 1)
                upper = min(math.pi * math.sqrt(n) / 2, 14.0)
            val = integrate.quad(f, 1e-7, upper, epsabs=0, epsrel=1e-8, limit=400, points=[0.05, 0.5, 1, 2, 4])[0]
            out.append((n, 2 * area(m) * area(m - 1) * val))
        print(f"   m={m}: " + ", ".join(f"n={n}: {v:.2f}" for n, v in out))
    print("   (integration in rho over [1e-7, min(14, pi sqrt(n)/2)]: |K| <= e^{-98} beyond 14, and rho^{m-1} J is bounded near 0, so both cut-offs are negligible)")


if __name__ == "__main__":
    main()
