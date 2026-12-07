"""Numerical sanity checks (evidence only; not used in any proof).

1. Monte Carlo check of the identity of Theorem 4.3 (HCIZ with complex arguments):
       Phi(x) = E exp(i sum_j x_j d_j),  d = diag(U Lambda U*),  U Haar on U(n),
   against  c_n i^{-n(n-1)/2} det[e^{i x_j lambda_k}] / (Delta(x) Delta(lambda)),  c_n = prod_{p<n} p!.
2. Second moment of Y = sum_j w_j d_j for centred w (Lemma 4.6):  E|Y|^2 = |w|^2 |lambda - mean|^2 / (n^2 - 1).
3. The examples of Section 8: P_3(z) = sum_{k<3} exp(i w^k z) (w = e^{2 pi i/3}) vanishes at the three points
   R_3 e^{i(-pi/6 + 2 pi k/3)}, where R_3 is the smallest positive zero of e^{-t} + 2 e^{t/2} cos(sqrt(3) t/2)
   (computed below), and P_4(z) = 2 cos z + 2 cosh z vanishes at (pi/2)(+-1 +- i).
Fixed seed; runs in a few seconds.
"""
import math
import numpy as np
from mpmath import mp, mpf, mpc, findroot, cos, cosh, pi, exp, sqrt, nsum, factorial, inf

rng = np.random.default_rng(2026)


def haar(n, size):
    z = (rng.standard_normal((size, n, n)) + 1j * rng.standard_normal((size, n, n))) / math.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=1, axis2=2)
    return q * (d / np.abs(d))[:, None, :]


def vandermonde(a):
    n = len(a)
    return np.prod([a[k] - a[j] for j in range(n) for k in range(j + 1, n)])


def check_hciz(n, samples=200000):
    x = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    lam = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    lam = lam / np.max(np.abs(lam))
    vals = []
    for _ in range(samples // 20000):
        U = haar(n, 20000)
        W = np.abs(U) ** 2
        d = W @ lam
        vals.append(np.exp(1j * (d @ x)))
    v = np.concatenate(vals)
    mc, se = v.mean(), v.std() / math.sqrt(len(v))
    cn = np.prod([math.factorial(p) for p in range(1, n)])
    M = np.exp(1j * np.outer(x, lam))
    exact = cn * (1j) ** (-n * (n - 1) // 2) * np.linalg.det(M) / (vandermonde(x) * vandermonde(lam))
    return mc, exact, se


def check_moment(n, samples=200000):
    w = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    w -= w.mean()
    lam = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    lam = lam / np.max(np.abs(lam))
    acc = []
    for _ in range(samples // 20000):
        U = haar(n, 20000)
        d = (np.abs(U) ** 2) @ lam
        acc.append(np.abs(d @ w) ** 2)
    a = np.concatenate(acc)
    exact = np.sum(np.abs(w) ** 2) * np.sum(np.abs(lam - lam.mean()) ** 2) / (n * n - 1)
    return a.mean(), exact, a.std() / math.sqrt(len(a))


if __name__ == "__main__":
    print(__doc__)
    for n in (2, 3, 4):
        mc, ex, se = check_hciz(n)
        print("HCIZ n = %d: Monte Carlo %s, formula %s, |diff|/s.e. = %.2f" % (n, np.round(mc, 5), np.round(ex, 5), abs(mc - ex) / se))
    for n in (3, 5):
        mc, ex, se = check_moment(n)
        print("E|Y|^2 n = %d: Monte Carlo %.5f, formula %.5f, |diff|/s.e. = %.2f" % (n, mc, ex, abs(mc - ex) / se))
    mp.dps = 30
    # P_3(z) = 3 F(-i z^3), F(u) = sum_j u^j/(3j)!; for u = -w^3 (w > 0): F = (e^{-w} + 2 e^{w/2} cos(sqrt(3) w/2))/3
    f = lambda w: exp(-w) + 2 * exp(w / 2) * cos(sqrt(3) * w / 2)
    R3 = findroot(f, 1.85)
    Fseries = lambda u: nsum(lambda j: u ** j / factorial(3 * j), [0, inf])
    print("R_3 = %s; check F(-R_3^3) = %s; F > 0 on (-R_3^3, 0]: min over grid = %s"
          % (mp.nstr(R3, 10), mp.nstr(Fseries(-R3 ** 3), 5), mp.nstr(min(f(R3 * k / 200) for k in range(200)), 5)))
    w = exp(2j * pi / 3)
    P3 = lambda z: sum(exp(1j * w ** k * z) for k in range(3))
    zs = [R3 * exp(1j * (-pi / 6 + 2 * pi * k / 3)) for k in range(3)]
    print("|P_3| at the three points R_3 e^{i(-pi/6 + 2 pi k/3)}:", [mp.nstr(abs(P3(z)), 3) for z in zs])
    print("|P_4| at (pi/2)(1+i):", mp.nstr(abs(2 * cos(pi / 2 * mpc(1, 1)) + 2 * cosh(pi / 2 * mpc(1, 1))), 3),
          "; pi/sqrt(2) =", mp.nstr(pi / sqrt(2), 10))
