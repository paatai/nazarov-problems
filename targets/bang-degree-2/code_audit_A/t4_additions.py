# Curated by Paata Ivanisvili
"""Tests of the auditor's additions.

A1  quotients with cancelling zeros: |(f/Pi)^(j)| <= M_{N+j} j!/(N+j)!
A3  A'(j) = K max(A(j), j), K = (1+m)/s, dominates the bound (8.1) for every nondecreasing A
A4  1/h leaves every class const*C_{lambda A} if (M_k/k!)^(1/k) is not almost increasing:
    lower bound for even derivatives at 0 of 1/(1-u), u = sum eps_n a_n cos(B_n y)
C3  converse for the Wronskian, m = 2: log(1/||W||) against 2(N_A(nu)+1) log(1/nu)
E   a quasianalytic A for which A^uparrow is not quasianalytic
"""
import numpy as np
from math import e, log, factorial, exp, comb, lgamma
from numpy.polynomial import polynomial as P
from fractions import Fraction

rng = np.random.default_rng(21)
xs = np.linspace(0, 1, 1201)


def sup_ders(c, J):
    out, d = [], np.array(c, float)
    for j in range(J + 1):
        out.append(np.abs(P.polyval(xs, d)).max())
        d = P.polyder(d) if len(d) > 1 else np.zeros(1)
    return out


def A1():
    worst = 0
    for trial in range(300):
        N = int(rng.integers(1, 6))
        z = rng.random(N)
        if rng.random() < 0.3:
            z[:] = z[0]
        Pi = np.array([1.0])
        for a in z:
            Pi = P.polymul(Pi, [-a, 1.0])
        f1 = rng.normal(size=int(rng.integers(1, 7)))
        f = P.polymul(Pi, f1)
        J = len(f1)
        nf, n1 = sup_ders(f, N + J), sup_ders(f1, J)
        for j in range(J):
            if nf[N + j] > 0:
                worst = max(worst, n1[j] / (nf[N + j] * factorial(j) / factorial(N + j)))
    print("A1: max ||f_1^(j)|| / (||f^(N+j)|| j!/(N+j)!) = %.4f (<= 1)" % worst)


def A3():
    worst = -9e9
    for trial in range(500):
        J = 400
        s, m = rng.uniform(0.2, 2), rng.uniform(0.2, 5)
        m = max(m, s)
        A = np.maximum.accumulate(np.exp(np.cumsum(rng.normal(0.02, 0.5, J)))) * 10.0 ** rng.uniform(-3, 2)
        if rng.random() < 0.5:   # plateaus and jumps
            A = np.repeat(np.cumprod(1 + rng.exponential(30.0, 20)), 20) * 0.1
        j = np.arange(1, J + 1)
        lt = np.concatenate([[0], np.cumsum(np.log(A) + log(m) - np.log(j))])
        up = np.concatenate([[0], np.cumsum(np.log(j))]) - np.arange(J + 1) * log(s) + np.logaddexp.accumulate(lt)
        K = (1 + m) / s
        lM = np.concatenate([[0], np.cumsum(np.log(K * np.maximum(A, j)))])
        worst = max(worst, (up - lM).max())
    print("A3: max log((8.1)/M'_j) = %.2e (<= 0)" % worst)


def A4():
    # single frequency: 1/(1 - eps a cos(B y)), exact even derivatives at 0 by the Fourier series
    ok = 9e9
    for trial in range(60):
        i = int(rng.integers(1, 7))
        A = np.sort(rng.exponential(1.0, i)) * 10.0 ** rng.uniform(-1, 1)
        M = float(np.prod(A))
        B = A[-1]
        eps = 2.0 ** (-int(rng.integers(3, 8)))
        a = M * B ** (-i)
        q = eps * a
        m = 2 * int(rng.integers(1, 5))
        k = m * i
        # 1/(1-q cos t) = (1 + 2 sum r^n cos nt)/sqrt(1-q^2), r = (1-sqrt(1-q^2))/q
        r = q / (1 + (1 - q * q) ** 0.5)
        n = np.arange(1, 4000)
        with np.errstate(under="ignore"):
            val = 2 * np.exp(n * np.log(r) + k * np.log(n * B)).sum() / (1 - q * q) ** 0.5
        low = 2 * (eps / 2) ** m * (M * m ** i) ** m
        ok = min(ok, val / low)
    print("A4: min |(1/(1-u))^(k)(0)| / lower bound = %.3f (>= 1)" % ok)


def C3():
    # f1 = 1/2, f2 = 1/2 + eps p(x): nu ~ eps, W ~ eps/2; f1 = x^a, f2 = x^b types
    rows = []
    for eps in (0.3, 0.1, 0.03, 0.01):
        f1, f2 = np.array([0.0, 0.5]), np.array([0.0, -0.5, eps])
        W = P.polysub(P.polymul(f1, P.polyder(f2)), P.polymul(P.polyder(f1), f2))
        w = np.abs(P.polyval(xs, W)).max()
        t = np.linspace(-1, 1, 4001)
        nu = min(np.abs((abs(u)) * np.sign(u) * P.polyval(xs, f1) + (1 - abs(u)) * P.polyval(xs, f2)).max() for u in t)
        rows.append("eps=%g: ||W||=%.3g, nu=%.3g" % (eps, w, nu))
    print("C3: f1 = x/2, f2 = -x/2 + eps x^2:", "; ".join(rows))


def E():
    Np, S1, S2 = 1, 0.0, 0.0
    ratio = 0.0
    for i in range(1, 40):
        al = 4 ** i * Np
        N = Np + 2 * al
        S1 += (N - Np) / al
        ratio = max(ratio, al / (Np + 1))
        S2 += (log(N) - log(Np)) / ratio     # sum of 1/(j ratio) over the block, upper bound for sum 1/A^up
        Np = N
    print("E: after 39 blocks sum 1/A = %.1f (grows by 2 per block), sum 1/A^uparrow <= %.3f (converges)" % (S1, S2))


if __name__ == "__main__":
    A1(); A3(); A4(); C3(); E()
