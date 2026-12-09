"""R8 supplement: smallest k with sup_{P^n_k} ||Delta g||_inf/||g||_inf = n (LP, tolerance 1e-9), larger n,
plus a high-precision certificate for one LP solution (rescaled so that max_j |G(j)| <= 1 exactly).
Run: OMP_NUM_THREADS=1 nice -n 10 python3 r8_threshold.py > r8_threshold.txt
"""
import numpy as np
import mpmath as mp
from numpy.polynomial import chebyshev as C
from scipy.optimize import linprog


def solve(n, k):
    u = 1.0 - 2.0 * np.arange(n + 1) / n
    V = C.chebvander(u, k)
    res = linprog(-(V[0] - V[1]), A_ub=np.vstack([V, -V]), b_ub=np.ones(2 * (n + 1)),
                  bounds=[(None, None)] * (k + 1), method="highs")
    return -res.fun, res.x


def kmin(n):
    lo, hi = 1, int(np.ceil(np.pi / (2 * np.arcsin(1 / np.sqrt(n))))) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if solve(n, mid)[0] >= 2 - 1e-9:
            hi = mid
        else:
            lo = mid + 1
    return lo


def certificate(n, k):
    mp.mp.dps = 40
    val, c = solve(n, k)
    cs = [mp.mpf(float(x)) for x in c]
    G = lambda j: mp.fsum(cs[i] * mp.chebyt(i, 1 - mp.mpf(2) * j / n) for i in range(k + 1))
    mx = max(abs(G(j)) for j in range(n + 1))
    ratio = (n / mp.mpf(2)) * (G(0) - G(1)) / mx
    return val, mx, ratio


if __name__ == "__main__":
    print("n  kmin_LP  kmin/sqrt(n)  kstar=pi/(2 arcsin n^-1/2)  (pi/2)sqrt(n)")
    for n in [100, 400, 900, 1600, 2500, 4900, 8100]:
        km = kmin(n)
        print(f"{n:5d} {km:4d} {km/np.sqrt(n):8.4f} {np.pi/(2*np.arcsin(1/np.sqrt(n))):10.4f} {np.pi/2*np.sqrt(n):10.4f}")
    for n, k in [(400, 27), (900, 40)]:
        val, mx, ratio = certificate(n, k)
        print(f"certificate n={n} k={k}: LP value M={val:.12f}, max_j|G(j)| (40 digits)={mp.nstr(mx, 15)}, "
              f"(n/2)(G(0)-G(1))/max|G| = {mp.nstr(ratio, 15)}  (n={n})")
