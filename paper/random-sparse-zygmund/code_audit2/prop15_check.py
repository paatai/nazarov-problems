"""Audit 2 spot checks for Proposition 1.5 (evidence only).

(1) Deterministic bound: for Lambda in [n] with J elements and an arc E of length m,
    lambda_min(T_E) <= m * ((pi n m)^(J-1) / (J-1)!)^2.
    Checked with mpmath at 120 digits for random Lambda and several (n, J, m).
(2) The consequence for F: max over n of the deterministic lower bound
    log C >= -log m + 2 log((N-1)!) - 2 (N-1) log(pi n m),  N = floor(n^p),
    compared with 2 p m^{-p} log(1/m) (n ~ 1/m) and with m^{-p/(1-p)}.
Run: python3 prop15_check.py  (single thread, a few seconds)
"""
import math
import random

import mpmath as mp

mp.mp.dps = 120


def lam_min_arc(Lam, m):
    """Smallest eigenvalue of T_E for E = [-m/2, m/2], spectrum Lam (exact entries)."""
    J = len(Lam)
    T = mp.matrix(J, J)
    for i in range(J):
        for j in range(J):
            r = Lam[j] - Lam[i]
            if r == 0:
                T[i, j] = mp.mpf(m)
            else:
                T[i, j] = mp.sin(mp.pi * r * m) / (mp.pi * r)
    ev = mp.eigsy(T, eigvals_only=True)
    return min(ev)


def bound(n, J, m):
    return mp.mpf(m) * ((mp.pi * n * m) ** (J - 1) / mp.factorial(J - 1)) ** 2


def part1():
    random.seed(1)
    print("Part 1: lambda_min(T_E) vs bound m((pi n m)^(J-1)/(J-1)!)^2")
    worst = 0.0
    for (n, J, m) in [(10, 4, 0.05), (20, 5, 0.02), (30, 6, 0.01), (50, 7, 0.005),
                      (40, 8, 0.01), (100, 6, 0.002), (12, 12, 0.08), (25, 9, 0.03)]:
        for trial in range(3):
            Lam = sorted(random.sample(range(1, n + 1), J))
            lm = lam_min_arc(Lam, m)
            b = bound(n, J, m)
            ratio = lm / b
            worst = max(worst, float(ratio))
            print(f"  n={n:4d} J={J:2d} m={m:<6} Lam={Lam}  lam_min={mp.nstr(lm, 6)}  bound={mp.nstr(b, 6)}  ratio={mp.nstr(ratio, 4)}")
    print(f"  max ratio lam_min/bound = {worst:.4g} (must be <= 1)")


def logbound(n, p, m):
    N = math.floor(n ** p)
    if N < 1:
        return -math.inf
    return -math.log(m) + 2 * math.lgamma(N) - 2 * (N - 1) * math.log(math.pi * n * m)


def part2():
    print("\nPart 2: best deterministic lower bound for log(1/F(m)) over n (N = floor(n^p))")
    for p in (0.6, 0.75, 0.9):
        print(f"  p={p}")
        for m in (1e-2, 1e-3, 1e-4):
            n1 = math.ceil(1 / m)
            at_n1 = logbound(n1, p, m)
            # scan n geometrically up to m^{-1/(1-p)} * 10
            best, bestn = -math.inf, None
            nmax = int(min(1e9, 10 * m ** (-1 / (1 - p))))
            n = n1
            while n <= nmax:
                v = logbound(n, p, m)
                if v > best:
                    best, bestn = v, n
                n = int(n * 1.05) + 1
            print(f"    m={m:g}: at n=ceil(1/m): {at_n1:.4g}   2p m^-p log(1/m) = {2*p*m**(-p)*math.log(1/m):.4g}"
                  f"   best over n: {best:.4g} at n={bestn}   m^(-p/(1-p)) = {m**(-p/(1-p)):.4g}"
                  f"   best/m^(-p/(1-p)) = {best*m**(p/(1-p)):.3g}")


if __name__ == "__main__":
    part1()
    part2()
