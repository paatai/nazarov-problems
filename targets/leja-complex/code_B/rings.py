"""Concentric golden rings: a mutually separated planar configuration with super-polynomial I_tau.

y_0 = 0; ring i (1 <= i <= L) carries the points rho_i * exp(2 pi i a alpha), a = 0..N_i-1, in this order,
rho_i = 3^i, alpha = (sqrt5-1)/2, N_i = F_{m_i} (F_1 = 1, F_2 = 2, ...); rings are listed from the inside out;
the last point is y_q = 3 rho_L.

Prints: exact log I_1 (dynamic programming), the decoupled lower bound
    sum_i c(N_i) - log(D / rho_1),   c(N) = min_{1<=l<=N} [ log f(N-l) + l log 2 ],
    f(M) = min over compositions (l_1,...,l_s) of M of prod P_{l_k}(alpha)   (Sudler products),
the (H)-based bound sum_i floor(m_i/2) log rho - log(D/rho_1) for rho = P_1(alpha) (numerical value of rho in (H)),
and D/Delta.
"""
import numpy as np
from itau import log_itau

ALPHA = (np.sqrt(5.0) - 1.0) / 2.0


def fib(m):
    F = [1, 2]
    while len(F) < m:
        F.append(F[-1] + F[-2])
    return F[m - 1]


def log_sudler(nmax, alpha=ALPHA):
    d = np.arange(1, nmax + 1)
    return np.concatenate([[0.0], np.cumsum(np.log(np.abs(2.0 * np.sin(np.pi * d * alpha))))])  # logP[l], logP[0]=0


def log_f(nmax, logP):
    lf = np.full(nmax + 1, np.inf)
    lf[0] = 0.0
    for M in range(1, nmax + 1):
        lf[M] = np.min(lf[M - 1::-1][:M] + logP[1:M + 1])   # l = 1..M : lf[M-l] + logP[l]
    return lf


def zeck(N):
    if N == 0:
        return 0
    F = [1, 2]
    while F[-1] <= N:
        F.append(F[-1] + F[-2])
    c = 0
    for x in reversed(F):
        if x <= N:
            N -= x
            c += 1
    return c


def configuration(L, ms):
    pts = [0.0 + 0.0j]
    for i in range(1, L + 1):
        rho = 3.0 ** i
        N = fib(ms[i - 1])
        a = np.arange(N)
        pts.extend(rho * np.exp(2j * np.pi * a * ALPHA))
    pts.append(3.0 ** (L + 1) + 0.0j)
    return np.array(pts)


def min_sep(y):
    z = y[:-1]
    best = np.inf
    for k in range(len(z)):
        d = np.abs(z[k + 1:] - z[k])
        if d.size:
            best = min(best, d.min())
    return best


def choose_m(i):
    """largest m with 4 * 3^i * alpha^m >= 4, i.e. separation of ring i at least 4 (see the proof)."""
    m = 1
    while (3.0 ** i) * ALPHA ** (m + 1) >= 1.0:
        m += 1
    return m


if __name__ == "__main__":
    rhoH = np.exp(log_sudler(1)[1])  # P_1(alpha)
    Lmax = 9
    ms = [choose_m(i) for i in range(1, Lmax + 1)]
    Nmax = fib(ms[-1])
    logP = log_sudler(Nmax)
    lf = log_f(Nmax, logP)
    # numerical check of (H) with rho = P_1 on the computed range
    zs = np.array([zeck(N) for N in range(1, Nmax + 1)])
    print("min_{1<=N<=%d} log P_N / z(N) = %.6f ;  log P_1 = %.6f" % (Nmax, np.min(logP[1:] / zs), logP[1]))
    print(" L      q    D/Delta   log(D/Delta)   exact log I_1   decoupled LB   (H)-LB[rho=P_1]   ratio exact/log(D/Delta)")
    for L in range(1, Lmax + 1):
        y = configuration(L, ms[:L])
        q = len(y) - 1
        D = np.max(np.abs(y[1:] - y[0]))
        Delta = min_sep(y) if q <= 6000 else None
        if Delta is None:
            Delta = 3.0  # proved lower bound (see constructor_B.md, Theorem 1); checked numerically for smaller L
        exact = log_itau(y) if q <= 12000 else np.nan
        cN = []
        for i in range(1, L + 1):
            N = fib(ms[i - 1])
            ell = np.arange(1, N + 1)
            cN.append(np.min(lf[N - ell] + ell * np.log(2.0)))
        lb = sum(cN) - np.log(D / 3.0)
        lbH = sum((m // 2) * np.log(rhoH) for m in ms[:L]) - np.log(D / 3.0)
        print("%2d %6d %10.1f %12.4f %15.4f %14.4f %16.4f %14.3f" % (L, q, D / Delta, np.log(D / Delta), exact, lb, lbH,
                                                                   exact / np.log(D / Delta)))
