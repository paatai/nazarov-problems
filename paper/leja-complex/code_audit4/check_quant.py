"""Theorems 8.7 and 8.8 of main.tex (closed forms; mpmath, 60 digits).

Theorem 8.8: Y_p = Y_{p,3}(V_{2^p}), q = p 2^p, D/Delta = 2^p 3^{p-1}, I_1 = (2/3)^{p-1} 2^{p^2}:
  (Q1) log I_1 >= (1/2) p^2 log 2;   (Q2) 0 < log(D/Delta) < p log 6, hence c (log D/Delta)^2 < (1/2) p^2 log 2;
  (Q3) the canonical ratio D*/Delta* (L = p >= 2: 3^{p-1}/min{1, 2 sin(pi 2^-p)}; p = 1: 1) lies in [1, D/Delta];
  (Q4) log q <= 2p, hence I_1 >= exp(log2/8 (log q)^2).
Theorem 8.7: for sample (tau, A, C) and L = floor(A) + 1, the first p with I_1(Y) > C (D/Delta)^A.
"""
import mpmath

mpmath.mp.dps = 60
ln2, ln3, ln6, ln32 = mpmath.log(2), mpmath.log(3), mpmath.log(6), mpmath.log(mpmath.mpf(3) / 2)
c = ln2 / (2 * ln6 ** 2)
print("c = log2/(2 (log 6)^2) =", mpmath.nstr(c, 12), "; log2/8 =", mpmath.nstr(ln2 / 8, 12))
print("discriminant log(3/2)(log(3/2) - 2 log 2) =", mpmath.nstr(ln32 * (ln32 - 2 * ln2), 12))
minQ1 = minQ2 = minQ4 = mpmath.inf
for p in range(1, 2001):
    logI = p * p * ln2 - (p - 1) * ln32
    logDD = p * ln2 + (p - 1) * ln3
    minQ1 = min(minQ1, logI - p * p * ln2 / 2)
    assert 0 < logDD < p * ln6
    minQ2 = min(minQ2, logI - c * logDD ** 2)
    if p >= 2:
        can = (p - 1) * ln3 - mpmath.log(min(1, 2 * mpmath.sin(mpmath.pi / 2 ** p)))
    else:
        can = mpmath.mpf(0)
    assert 0 <= can <= logDD, p
    logq = p * ln2 + mpmath.log(p)
    assert logq <= 2 * p
    minQ4 = min(minQ4, logI - ln2 / 8 * logq ** 2)
print("p = 1..2000: min(log I_1 - p^2 log2/2) =", mpmath.nstr(minQ1, 8),
      "; min(log I_1 - c log^2(D/Delta)) =", mpmath.nstr(minQ2, 8),
      "; min(log I_1 - log2/8 log^2 q) =", mpmath.nstr(minQ4, 8), "(all must be >= 0)")
print("canonical ratio in [1, D/Delta] and log q <= 2p: checked for p = 1..2000")

print("Theorem 8.7, first p with I_1(Y_{L,3}(V_{2^p})) > C (D/Delta)^A, L = floor(A)+1:")
for A, C in [(0, 1e6), (1, 10), (2.5, 1e3), (5, 1e9), (10, 1)]:
    L = int(A) + 1
    for p in range(1, 100000):
        lhs = (L - 1) * mpmath.log(mpmath.mpf(2) / 3) + p * L * ln2
        rhs = mpmath.log(C) + A * (p * ln2 + (L - 1) * ln3)
        if lhs > rhs:
            print(f"  A={A}, C={C:g}, L={L}: p={p} (q = {L * 2 ** p})")
            break
