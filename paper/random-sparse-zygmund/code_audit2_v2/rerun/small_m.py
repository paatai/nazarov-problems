"""Small arcs (Proposition 1.5; evidence only).

For Lambda in [n] with #Lambda = N and an arc E of length m, Proposition 1.5 gives
    lambda(E, Lambda) <= m ((pi n m)^(N-1) / (N-1)!)^2,
while Lemma 2.3 gives lambda(E, Lambda) >= c_N(m) = (m/2)(m/28)^(2N-2).
For one random A_n (p = 0.6, fixed seed) and m = 1/n this script computes lambda(E, A_n) exactly
(mpmath, 160 digits) and prints it between the two bounds, together with log(lambda)/log(m).

Usage: python3 small_m.py > small_m.txt
"""
import math
import mpmath as mp
import numpy as np

mp.mp.dps = 160
rng = np.random.default_rng(7)


def lam_min_arc(Lam, m):
    """smallest eigenvalue of (chi_E^(lambda' - lambda)) for the arc E = [-m/2, m/2]."""
    N = len(Lam)
    T = mp.matrix(N, N)
    for a in range(N):
        for b in range(N):
            r = int(Lam[b] - Lam[a])
            T[a, b] = mp.mpf(m) if r == 0 else mp.sin(mp.pi * r * m) / (mp.pi * r)
    return min(mp.eigsy(T, eigvals_only=True))


if __name__ == "__main__":
    p = 0.6
    print("   n    N   m=1/n    c_N(m)           lambda(E,A_n)    upper bound      log(lambda)/log(m)")
    for n in (16, 32, 64, 128, 256, 512):
        N = int(math.floor(n ** p))
        Lam = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        m = mp.mpf(1) / n
        lm = lam_min_arc(Lam, m)
        upper = m * ((mp.pi * n * m) ** (N - 1) / mp.factorial(N - 1)) ** 2
        lower = m / 2 * (m / 28) ** (2 * N - 2)
        print(f"{n:4d} {N:4d}  {float(m):.4f}  {mp.nstr(lower, 6):>15}  {mp.nstr(lm, 6):>15}  "
              f"{mp.nstr(upper, 6):>15}   {float(mp.log(lm) / mp.log(m)):.2f}")
