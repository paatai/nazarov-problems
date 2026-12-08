"""Audit 2, script 2: explicit examples of the paper, checked numerically (evidence only).

(1) Prop 1.1: Gaussian, e^{pi ab}(alpha_f(a)+beta_f(b)) on the ray a=2b, with exact erfc formulas.
(2) Remark 8.3: outer function with two moduli; |h^(1)| versus 4G/pi (log 1/G + K); ratio to Nazarov's bound -> 4/(pi e).
(3) Remark 8.4: G(N^{-1/2} sum_{k<N} z^k) = N^{-1/2}.
(4) Intro example (no uniform inequality): alpha_f(a) <= (pi/2) eta^2.
(5) Bell/Stirling identity used in Step 3 of Lemma 6.1: sum over set partitions with k blocks of prod (|B|-1)! = c(l,k).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import mpmath as mp
from itertools import product
from math import factorial

mp.mp.dps = 30
print("(1) Gaussian threshold, ray a = 2b")
for b in (1, 2, 4, 8, 16):
    a = 2 * b
    # exact: int_x^inf e^{-c t^2} dt = (1/2) sqrt(pi/c) erfc(x sqrt c)
    alpha = mp.sqrt(mp.pi / (mp.pi / 2)) / 2 * mp.erfc(a * mp.sqrt(mp.pi / 2))
    beta = mp.sqrt(mp.pi / (2 * mp.pi)) / 2 * mp.erfc(b * mp.sqrt(2 * mp.pi))
    alpha_q = mp.quad(lambda t: mp.e ** (-mp.pi * t * t / 2), [a, a + 1, a + 4, mp.inf])
    print(f"   (quadrature cross-check of alpha: rel. diff {mp.nstr(abs(alpha_q / alpha - 1), 3)})")
    val = mp.e ** (mp.pi * a * b) * (alpha + beta)
    bound = 1 / (2 * mp.pi * b) + 1 / (4 * mp.pi * b)
    print(f"   b={b:3d}: e^(pi ab)(alpha+beta) = {mp.nstr(val, 8)}  <= 3/(4 pi b) = {mp.nstr(bound, 8)}: {val <= bound}")
# rearrangement check: |{|f|>y}| = 2 sqrt(log(1/y)/pi) and f*(t) = e^{-pi t^2/4}
y = mp.mpf("0.3")
t = 2 * mp.sqrt(mp.log(1 / y) / mp.pi)
print(f"   f*(|{{|f|>y}}|) = {mp.nstr(mp.e ** (-mp.pi * t * t / 4), 10)} vs y = {y}")

print("(2) Remark 8.3: two-valued outer function")
M = 1 << 16
ts = (np.arange(M) + 0.5) / M
for yv in (1.0, 3.0, 8.0, 20.0):
    K = 0.5 * np.log(2 - np.exp(-2 * yv))
    logmod = np.where(np.abs(((ts + 0.5) % 1.0) - 0.5) < 0.25, -yv, K)
    c = np.fft.fft(logmod) / M  # c[k] = int log|h| e^{-2 pi i k t}
    # outer function: log h = c0 + 2 sum_{k>=1} c_k z^k ; h = exp(log h): Taylor coefficients via series
    G = np.exp(c[0].real)
    h1 = G * 2 * c[1]  # first Taylor coefficient of exp(c0 + 2 c1 z + ...)
    l2 = np.mean(np.exp(2 * logmod))
    pred = 4 * G / np.pi * (np.log(1 / G) + K)
    naz = np.e * (1 + np.log(1 / G)) * G
    print(f"   y={yv:5.1f}: ||h||^2={l2:.12f} G={G:.6e} |h^(1)|={abs(h1):.6e} formula={pred:.6e} ratio to Nazarov bound={abs(h1)/naz:.4f} (4/(pi e)={4/(np.pi*np.e):.4f})")

print("(3) Remark 8.4: G of normalized Dirichlet-type polynomial")
for N in (5, 50, 500):
    MM = 1 << 18
    tt = (np.arange(MM) + 0.37) / MM
    z = np.exp(2j * np.pi * tt)
    hv = np.polyval(np.ones(N), z) / np.sqrt(N)
    G = np.exp(np.mean(np.log(np.abs(hv))))
    print(f"   N={N}: G(h)={G:.8f}  N^(-1/2)={N**-0.5:.8f}")

print("(4) Intro example: int (1+x^2)^{-2} dx =", mp.nstr(mp.quad(lambda x: (1 + x * x) ** -2, [-mp.inf, mp.inf]), 15), " pi/2 =", mp.nstr(mp.pi / 2, 15))

print("(5) Stirling identity sum_{pi, k blocks} prod (|B|-1)! = c(l,k)")


def set_partitions(n):
    if n == 0:
        yield []
        return
    for p in set_partitions(n - 1):
        for i in range(len(p)):
            yield p[:i] + [p[i] + [n - 1]] + p[i + 1:]
        yield p + [[n - 1]]


def stirling1(l, k):
    # unsigned Stirling numbers of the first kind via recursion
    S = [[0] * (l + 1) for _ in range(l + 1)]
    S[0][0] = 1
    for n in range(1, l + 1):
        for j in range(1, n + 1):
            S[n][j] = S[n - 1][j - 1] + (n - 1) * S[n - 1][j]
    return S[l][k]


allok = True
for l in range(1, 9):
    tot = {}
    for p in set_partitions(l):
        k = len(p)
        w = 1
        for B in p:
            w *= factorial(len(B) - 1)
        tot[k] = tot.get(k, 0) + w
    for k in range(1, l + 1):
        allok &= tot.get(k, 0) == stirling1(l, k)
print("   identity holds for l <= 8:", allok)
# rising factorial identity
x = mp.mpf("2.7")
for l in (3, 6):
    lhs = mp.fsum(stirling1(l, k) * x ** k for k in range(l + 1))
    rhs = mp.rf(x, l)
    print(f"   sum_k c({l},k) x^k = {mp.nstr(lhs, 12)}, x(x+1)...(x+{l-1}) = {mp.nstr(rhs, 12)}")
