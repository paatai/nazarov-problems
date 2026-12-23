# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (floating point).  R(p) = pi mu(p) / (Gamma(p) |sin(pi p/2)|) = 2 dist(F_p, B_1), F_p(x) = p int_1^inf t^{-p-1} cos(tx) dt,
computed by a Remez iteration directly on the half-line: G = d cos x + sum_{k=0}^{K} c_k S_k(x),
S_0 = sin x / x, S_k = sinc(x - pi k) + sinc(x + pi k), alternation points 0 = x_0 < x_1 < ... < x_{K+1}.
Usage: python3 distance.py p1 p2 ...
"""
import sys
from mpmath import mp, mpf, matrix, lu_solve, pi, sin, cos, gamma, rf, factorial, sqrt, eigsy, log, e as E1, expint, exp

mp.dps = 40


def F(p, x):
    # p int_1^inf t^{-p-1} cos(tx) dt = p Re E_{p+1}(-ix)
    return mpf(1) if x == 0 else (p * expint(p + 1, mp.mpc(0, -x))).real


def lam(p, N=30):
    """top eigenvalue lambda(p) of the operator (2/Gamma(p)) K_p of Section 5, from its matrix in the Laguerre functions"""
    M = matrix(N, N)
    for i in range(N):
        for j in range(N):
            M[i, j] = 2 * p * sqrt(rf(p + 1, i) * rf(p + 1, j) / (factorial(i) * factorial(j))) * factorial(i + j) / rf(2 * p + 1, i + j + 1)
    return max(eigsy(M, eigvals_only=True))


def S(k, x):
    sc = lambda y: mpf(1) if y == 0 else sin(y) / y
    return sc(x) if k == 0 else sc(x - pi * k) + sc(x + pi * k)


def R(p, K=14, iters=30, verbose=False):
    p = mpf(p)
    # start: x_{j+1} = pi j + small
    xs = [mpf(0), sqrt(2 * p) if p < mpf('0.5') else min(mpf(1) + p / 4, mpf(2.6))] + [pi * j + min(mpf(1), p / (pi * j)) for j in range(1, K + 1)]
    for it in range(iters):
        n = K + 2
        A = matrix(n, n)
        b = matrix(n, 1)
        for i, x in enumerate(xs):
            A[i, 0] = cos(x) + (-1) ** i          # G(x_i) + (-1)^i d = F(x_i)
            for k in range(K + 1):
                A[i, k + 1] = S(k, x)
            b[i] = F(p, x)
        c = lu_solve(A, b)
        d = c[0]
        D = lambda x: F(p, x) - d * cos(x) - sum(c[k + 1] * S(k, x) for k in range(K + 1))
        new = [mpf(0)]
        h = mpf(10) ** (-10)
        shift = mpf(0)
        for x in xs[1:]:
            y = x
            for _ in range(3):
                d1 = (D(y + h) - D(y - h)) / (2 * h)
                d2 = (D(y + h) - 2 * D(y) + D(y - h)) / h ** 2
                st = -d1 / d2
                st = max(min(st, mpf('0.3') * y), -mpf('0.3') * y)
                y += st
                if abs(st) < mpf(10) ** (-14):
                    break
            new.append(y)
            shift = max(shift, abs(y - x))
        xs = new
        if shift < mpf(10) ** (-11):
            break
    return 2 * d, xs


if __name__ == "__main__":
    for a in sys.argv[1:]:
        p = mpf(a)
        r1, _ = R(p, 10)
        r2, xs = R(p, 14)
        l = lam(p)
        mu = r2 * gamma(p) * abs(sin(pi * p / 2)) / pi
        print(f"p={a}: R(p)={mp.nstr(r2, 14)} (K=10: {mp.nstr(r1, 14)}), lambda(p)={mp.nstr(l, 14)}, 3^p (R-lambda)={mp.nstr((r2 - l) * 3 ** p, 8)}, mu(p)={mp.nstr(mu, 12)}"
              + (f"; 1/2-(p/4)log(e/2p)={mp.nstr(mpf(1)/2 - p/4*log(E1/(2*p)), 10)}, difference/(p^2 log^2(1/p))={mp.nstr((mu - (mpf(1)/2 - p/4*log(E1/(2*p)))) / (p**2 * log(1/p)**2), 5)}, x_1/sqrt(2p)={mp.nstr(xs[1]/sqrt(2*p),6)}" if p < mpf('0.4') else ""), flush=True)
