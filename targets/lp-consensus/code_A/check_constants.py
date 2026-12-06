"""Evaluate the explicit (rigorous) bounds of constructor_A.md, Section 2, for a range of n.

LB(n) = (1/2) * Pi_G * ( n*ln(min(h,z)/2) - n - 2 ),  where (q = 1 - 1/N, N = n+1)
  Pi_G = q^k1 - q^(k2+1) - 4/((n-1) q^k2) - 4 q^k1/((n-1)(1-q^k1)^2),
  h = 1 + (n-1)(1-q^k1)/2,  z = (n-1) q^k2 / 2,  k1 = ceil(alpha N), k2 = floor(beta N).
UB2_i(n)  = N + 2^(-n/4) (N ln 64 + N + 1)                      (p=2, eps=1/4)
UB2_ii(n) = N + 2^(-sqrt(n)/2) (N ln(16 n) + N + 1)             (p=2, eps=1/(2 sqrt n))
Also the analytic simplification used in the text (Prop. 2.11) is checked against the exact LB.
"""
import math
import numpy as np


def LB(n, alpha=math.log(5 / 4), beta=math.log(5)):
    N = n + 1
    lq = math.log1p(-1 / N)
    k1 = math.ceil(alpha * N)
    k2 = math.floor(beta * N)
    qk1 = math.exp(k1 * lq)
    qk2 = math.exp(k2 * lq)
    PiG = qk1 - qk2 * math.exp(lq) - 4 / ((n - 1) * qk2) - 4 * qk1 / ((n - 1) * (1 - qk1) ** 2)
    h = 1 + (n - 1) * (1 - qk1) / 2
    z = (n - 1) * qk2 / 2
    second = n * math.log(min(h, z) / 2) - n - 2
    return 0.5 * max(PiG, 0) * max(second, 0), PiG, h, z


def LB_simplified(n):
    """Analytic lower bound of Prop. 2.11 (alpha=ln(5/4), beta=ln 5), valid for n >= 1000."""
    PiG = 0.6 - 102 / (n - 1)
    second = n * (math.log(n - 1) - math.log(20) - 1) - 4
    return 0.5 * PiG * second


def UB2_i(n):
    N = n + 1
    return N + 2 ** (-n / 4) * (N * math.log(64) + N + 1)


def UB2_ii(n):
    N = n + 1
    return N + 2 ** (-math.sqrt(n) / 2) * (N * math.log(16 * n) + N + 1)


if __name__ == "__main__":
    print(" n        LB/(N ln n)  LBsimp/(N ln n)  LBsimp<=LB  PiG     UB2_i/N   UB2_ii/N")
    worst_simp = 1e9
    ok = True
    for n in [3, 10, 100, 500, 1000, 2000, 5000, 10**4, 10**5, 10**6, 10**8, 10**12]:
        lb, PiG, h, z = LB(n)
        lbs = LB_simplified(n) if n >= 1000 else float('nan')
        N = n + 1
        print(f"{n:<9d} {lb/(N*math.log(n)):.4f}       {lbs/(N*math.log(n)):.4f}          "
              f"{(lbs <= lb + 1e-9) if n >= 1000 else '-'}     {PiG:.4f}  {UB2_i(n)/N:.6f}  {UB2_ii(n)/N:.6f}")
    # dense check of the claims used in the text for 1000 <= n <= 10^7 (log-spaced plus all n <= 20000)
    ns = sorted(set(list(range(1000, 20001)) + [int(x) for x in np.logspace(math.log10(20001), 7, 4000)]))
    min_ratio = 1e9
    for n in ns:
        lb, PiG, h, z = LB(n)
        lbs = LB_simplified(n)
        N = n + 1
        if lbs > lb + 1e-9:
            ok = False
            print("simplification fails at", n)
        min_ratio = min(min_ratio, lbs / (N * math.log(n)))
        if UB2_i(n) > 1.0002 * N or UB2_ii(n) > 1.0002 * N:
            ok = False
            print("UB fails at", n)
    print("all checks ok:", ok, "; min over grid of LBsimp/(N ln n) for n>=1000:", round(min_ratio, 5))
    # asymptotics of LB with optimized alpha, beta
    for n in [10**6, 10**9, 10**15]:
        best = max((LB(n, a, b)[0], a, b) for a in [0.01, 0.02, 0.05, 0.1, 0.2] for b in [3, 5, 8, 12])
        print(f"n={n:.0e}: best LB/(N ln n) = {best[0]/((n+1)*math.log(n)):.4f} at alpha={best[1]}, beta={best[2]}")
