"""Checks for Lemma 3.1 (Nik) and Lemma 4.1 (Mar) of blind_B2.md.

1. Explicit M_0(s, Lambda) of Lemma 4.1 versus empirical sup|f'|/sup|f| on random and near-confluent examples
   (polynomial limits p(u_eps), u_eps(t) = (e^{i eps t}-1)/(i eps), p = Chebyshev T_{s-1}(2t-1), which has Markov ratio
   2(s-1)^2 on [0,1]).
2. Moment growth |m_r| <= M gamma^r (Step 3 of Lemma 4.1) in high precision for near-confluent frequencies.
3. Nikolskii ratio sup|f| / ||f||_{L^2(I)} versus N = sqrt(2) (2 A_N)^{s-1}, A_N = 316.
Numerics are evidence only.
"""
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import mpmath as mp
import numpy as np
from numpy.polynomial import chebyshev as C

rng = np.random.default_rng(7)
A_N = 316.0


def M0_explicit(s, lam):
    gamma = max(1.0, s * lam / math.log(2))
    K = 1.0 if s == 1 else (2.0 * (s - 1) ** 2) ** (s - 1)
    delta = min(1.0, math.factorial(s) / (2 * math.e * K * gamma**s))
    return 2 * K * gamma * math.exp(gamma) * delta ** (-(s - 1))


def ratio_markov(rho, c, grid):
    E = np.exp(1j * np.outer(grid, rho))
    f = E @ c
    fp = E @ (1j * rho * c)
    return np.max(np.abs(fp)) / np.max(np.abs(f))


def poly_limit(s, eps, grid):
    """f = T_{s-1}(2 u_eps - 1) expanded in exp(i k eps t), k = 0..s-1; returns (rho, c)."""
    # T_{s-1}(2u-1) = sum_l a_l u^l ; u^l = ((e^{i eps t}-1)/(i eps))^l = (i eps)^{-l} sum_k binom(l,k) (-1)^{l-k} e^{i k eps t}
    cheb = np.zeros(s)
    cheb[-1] = 1.0
    mono = C.cheb2poly(cheb)  # coefficients in x of T_{s-1}(x)
    # substitute x = 2u - 1
    pu = np.zeros(s)
    for d, coef in enumerate(mono):
        # (2u-1)^d
        for l in range(d + 1):
            pu[l] += coef * math.comb(d, l) * (2.0**l) * ((-1.0) ** (d - l))
    cvec = np.zeros(s, complex)
    for l in range(s):
        for k in range(l + 1):
            cvec[k] += pu[l] * math.comb(l, k) * ((-1.0) ** (l - k)) / ((1j * eps) ** l)
    rho = eps * np.arange(s)
    return rho, cvec


def moment_check(s, lam, eps, digits=60):
    mp.mp.dps = digits
    rho = [mp.mpf(lam) * mp.rand() if eps is None else mp.mpf(eps) * k for k in range(s)]
    c = [mp.mpc(mp.randmatrix(1)[0], mp.randmatrix(1)[0]) for _ in range(s)]
    if eps is not None:  # coefficients with heavy cancellation (divided-difference-like)
        c = [mp.mpf(1) / (mp.mpf(eps) ** (s - 1)) * (-1) ** k * mp.binomial(s - 1, k) for k in range(s)]
    gamma = max(1.0, s * lam / math.log(2))
    m = [sum(ck * rk**r for ck, rk in zip(c, rho)) for r in range(80)]
    M = max(abs(m[l]) for l in range(s))
    worst = max(abs(m[r]) / (M * mp.mpf(gamma) ** r) for r in range(80))
    return float(worst)


if __name__ == "__main__":
    grid = np.linspace(0.0, 1.0, 20001)
    print("Lemma 4.1: explicit M0 versus empirical Markov ratios")
    for s in [1, 2, 3, 4, 5]:
        for lam in [0.5, 2.0, 8.0]:
            M0 = M0_explicit(s, lam)
            emp = 0.0
            for _ in range(300):
                rho = rng.uniform(0, lam, size=s)
                c = rng.normal(size=s) + 1j * rng.normal(size=s)
                emp = max(emp, ratio_markov(rho, c, grid))
            if s >= 2:
                rho, c = poly_limit(s, 1e-3 * lam, grid)
                pl = ratio_markov(rho, c, grid)
            else:
                pl = float("nan")
            print(f"  s={s} Lambda={lam:4.1f}  M0={M0:.3e}  random max={emp:8.3f}  poly-limit={pl:8.3f}"
                  f"  (2(s-1)^2={2*(s-1)**2})")
    print("Lemma 4.1 Step 3: max_r |m_r|/(M gamma^r) (must be <= 1)")
    for s in [2, 3, 5, 8]:
        for lam in [0.5, 5.0]:
            w_rand = max(moment_check(s, lam, None) for _ in range(20))
            w_conf = moment_check(s, lam, 1e-6 * lam / s)
            print(f"  s={s} Lambda={lam}: random {w_rand:.4f}, near-confluent {w_conf:.4f}")
    print("Lemma 3.1: sup|f| / ||f||_2 versus N")
    xg, wg = np.polynomial.legendre.leggauss(400)
    tg = (xg + 1) / 2
    wg = wg / 2
    for s in [1, 2, 3, 4]:
        N = math.sqrt(2) * (2 * A_N) ** (s - 1)
        emp = 0.0
        for lam in [0.5, 5.0, 50.0]:
            for _ in range(300):
                rho = rng.uniform(0, lam, size=s)
                c = rng.normal(size=s) + 1j * rng.normal(size=s)
                f = np.exp(1j * np.outer(grid, rho)) @ c
                fq = np.exp(1j * np.outer(tg, rho)) @ c
                emp = max(emp, np.max(np.abs(f)) / math.sqrt(np.sum(wg * np.abs(fq) ** 2)))
            if s >= 2:
                rho, c = poly_limit(s, 1e-3, grid)
                f = np.exp(1j * np.outer(grid, rho)) @ c
                fq = np.exp(1j * np.outer(tg, rho)) @ c
                emp = max(emp, np.max(np.abs(f)) / math.sqrt(np.sum(wg * np.abs(fq) ** 2)))
        print(f"  s={s}: N={N:.3e}, empirical max={emp:.3f}  (polynomial bound sqrt(s^2)={s})")
