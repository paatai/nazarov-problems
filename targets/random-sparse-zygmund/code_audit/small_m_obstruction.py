"""Deterministic small-m obstruction: no F satisfying Q can be polynomial in m.

For any Lambda in [1,n] with #Lambda = N and any arc E of length m, divided differences (Hermite-Genocchi) give
    lambda_min(T_E) <= m * ((2 pi n m)^(N-1) / (N-1)!)^2 .
With m ~ 1/n and N = floor(n^p) this is exp(-(2p-o(1)) m^(-p) log(1/m)), so log(lambda_min)/log(m) is unbounded.
This script computes lambda_min exactly (mpmath, 160 digits) for random A_n, m = 1/n, and prints it next to the bound.
"""
import math
import mpmath as mp
import numpy as np

mp.mp.dps = 160
rng = np.random.default_rng(7)


def lam_min_arc(Lam, m):
    N = len(Lam)
    T = mp.matrix(N, N)
    for a in range(N):
        for b in range(N):
            r = int(Lam[b] - Lam[a])
            if r == 0:
                T[a, b] = mp.mpf(m)
            else:
                x = mp.pi * r * m
                T[a, b] = mp.mpf(m) * mp.exp(1j * x) * mp.sin(x) / x
    ev = mp.eighe(T, eigvals_only=True)
    return min(ev)


if __name__ == "__main__":
    p = 0.6
    print(" n     N   m=1/n   lambda_min        bound            log(lambda_min)/log(m)")
    for n in (16, 32, 64, 128, 256, 512):
        N = int(math.floor(n ** p))
        Lam = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        m = mp.mpf(1) / n
        lm = lam_min_arc(Lam, m)
        bound = m * ((2 * mp.pi * n * m) ** (N - 1) / mp.factorial(N - 1)) ** 2
        print(f"{n:4d} {N:4d}  {float(m):.4f}  {mp.nstr(lm, 6):>14}  {mp.nstr(bound, 6):>14}   {float(mp.log(lm) / mp.log(m)):.2f}")
