"""Per-ring cost c(N) = min_{1<=l<=N} [ log f(N-l) + l log 2 ] for the golden rotation, with Sudler products
P_l(alpha) = prod_{d<=l} |2 sin(pi d alpha)| evaluated in 50-digit arithmetic (mpmath) and stored as float64 logs;
the composition minimum f(M) = min over compositions of M of prod P_{l_k} is computed by an exact min-plus DP.

Rounding: each log P_l is accurate to ~1e-15 relative after the 50-digit evaluation; the DP adds at most N such
numbers, so every printed value is accurate to better than 1e-9 (far below the 1e-3 resolution used below).
Also prints min_{N} log P_N / z(N) (numerical check of hypothesis (H) with rho = P_1).
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 50
ALPHA = (mp.sqrt(5) - 1) / 2


def fibs(mmax):
    F = [1, 2]
    while len(F) < mmax:
        F.append(F[-1] + F[-2])
    return F


def log_sudler(nmax):
    out = np.zeros(nmax + 1)
    acc = mp.mpf(0)
    for d in range(1, nmax + 1):
        acc += mp.log(abs(2 * mp.sin(mp.pi * d * ALPHA)))
        out[d] = float(acc)
    return out


def log_f(nmax, logP):
    lf = np.full(nmax + 1, np.inf)
    lf[0] = 0.0
    for M in range(1, nmax + 1):
        lf[M] = np.min(lf[M - 1::-1][:M] + logP[1:M + 1])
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


if __name__ == "__main__":
    mmax = 21
    F = fibs(mmax)
    Nmax = F[mmax - 1]
    logP = log_sudler(Nmax)
    lf = log_f(Nmax, logP)
    z = np.array([zeck(N) for N in range(1, Nmax + 1)])
    print("Nmax = %d;  min_N log P_N / z(N) = %.6f at N = %d;  log P_1 = %.6f"
          % (Nmax, np.min(logP[1:] / z), 1 + int(np.argmin(logP[1:] / z)), logP[1]))
    print(" m    F_m     c(F_m)   argmin l   floor(m/2) log P_1   c(F_m)/log 3 - 1")
    for m in range(2, mmax + 1):
        N = F[m - 1]
        ell = np.arange(1, N + 1)
        vals = lf[N - ell] + ell * np.log(2.0)
        c = vals.min()
        print("%2d %6d %10.4f %9d %14.4f %16.4f" % (m, N, c, 1 + int(np.argmin(vals)), (m // 2) * logP[1],
                                                    c / np.log(3.0) - 1.0))
