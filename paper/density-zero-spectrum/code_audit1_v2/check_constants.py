"""Paper audit 1 of version 2 (density-zero-spectrum): scratch checks of constants.

Evidence only. Run: nice -n 10 timeout 600 python3 -B check_constants.py
Labels refer to the version-2 numbering (main.tex md5 272b4fc3...).

A. Proposition 8.10(c): the proof's choices (N with sum_{j>=N} a_j <= 1/16 and
   k_N >= 17 max{W, r_N}; Lemma 3.5 with eta_j = k_j/k_{j+1}, P_0 = (1+eta_N)/k_N),
   carried out in exact rational arithmetic on truncated skeletons with unbounded
   weights A_j; checks the final bound ||P lambda|| + P W <= 3/16 on all of Lambda_{<=J}.
B. Proposition 8.12(ii), (iii) for theta = 11/2, A = 1, W = 1: brute-force fibre counts
   against c_2 N^s (all N >= 1) and c_1 N^s (large N).
C. Proposition 8.8: the non-concentration bound P(||rho m|| < c_*) <= 1/2 with
   c_* = 1/(4 D (kappa+2)), computed exactly for piecewise-constant densities.
"""
from fractions import Fraction as Fr
from itertools import product
from math import floor, ceil, log
import bisect
import random


def dist_to_Z(x):
    return abs(x - round(x))


def dist_to_Z_exact(x):
    n = floor(x)
    return min(x - n, n + 1 - x)


# ---------------------------------------------------------------- A
def check_sharp_c(ks, As, W):
    """ks[1..L+1], As[1..L]; skeleton uses indices 1..L, eta_j = k_j/k_{j+1}."""
    L = len(As) - 1
    a = {j: Fr(As[j]) * ks[j] / ks[j + 1] for j in range(1, L + 1)}
    r = {1: Fr(0)}
    for j in range(1, L + 1):
        r[j + 1] = r[j] + As[j] * ks[j]
    N = None
    for n in range(1, L + 1):
        if sum(a[j] for j in range(n, L + 1)) <= Fr(1, 16) and ks[n] >= 17 * max(W, r[n]):
            N = n
            break
    assert N is not None
    eta = {j: ks[j] / ks[j + 1] for j in range(1, L + 1)}
    P0 = (1 + eta[N]) / ks[N]
    # Lemma 3.5 hypotheses
    assert ks[N] >= (1 + eta[N]) / P0
    for j in range(N, L):
        assert ks[j + 1] >= (1 + 2 * eta[j + 1]) * ks[j] / (2 * eta[j])
    lo, hi = (1 - eta[N]) / ks[N], (1 + eta[N]) / ks[N]
    assert 0 < lo and hi <= P0
    for j in range(N, L):
        k, e = ks[j + 1], eta[j + 1]
        n = ceil(lo * k + e)
        nlo, nhi = (n - e) / k, (n + e) / k
        assert lo <= nlo and nhi <= hi, (j, lo, hi, nlo, nhi)
        lo, hi = nlo, nhi
    P = (lo + hi) / 2
    for j in range(N, L + 1):
        assert dist_to_Z_exact(P * ks[j]) <= eta[j]
    worst = Fr(0)
    ranges = [range(-As[j], As[j] + 1) for j in range(1, L + 1)]
    for ms in product(*ranges):
        lam = sum(m * ks[j + 1] for j, m in enumerate(ms))
        v = dist_to_Z_exact(P * lam) + P * W
        if v > worst:
            worst = v
    return N, float(P0 * max(W, r[N])), float(worst)


print("A. Proposition 8.10(c), exact arithmetic")
for name, ks, As, W in [
    ("k_j=8^(j^2), A_j=j, W=1", {j: Fr(8) ** (j * j) for j in range(1, 7)}, [0, 1, 2, 3, 4, 5], Fr(1)),
    ("k_j=2^(j^2+3j), A_j=1, W=5", {j: Fr(2) ** (j * j + 3 * j) for j in range(1, 9)}, [0] + [1] * 7, Fr(5)),
    ("k_j=40^j j!^3, A_j=j^2, W=1/3", None, [0, 1, 4, 9, 16], Fr(1, 3)),
]:
    if ks is None:
        from math import factorial
        ks = {j: Fr(40) ** j * factorial(j) ** 3 for j in range(1, 6)}
    N, p0bound, worst = check_sharp_c(ks, As, W)
    print(f"  {name}: N={N}, P0*max(W,r_N)={p0bound:.5f} (<=1/16), "
          f"max ||P lambda||+PW = {worst:.5f} (<= 3/16 = 0.1875: {worst <= 0.1875})")

# ---------------------------------------------------------------- B
print("B. Proposition 8.12, theta = 11/2, A = 1, W = 1")
theta, W, A = 5.5, 1.0, 1
s = log(2 * A + 1) / log(theta)
Jmax = 10
kk = [W * theta ** j for j in range(1, Jmax)]
lam = [0.0]
for k in kk:
    lam = [x + m * k for x in lam for m in (-1, 0, 1)]
lam.sort()


def count(alpha, c, lo_n, hi_n):
    """#{n integer in [lo_n, hi_n] : alpha + n c in Lambda + [-W, W]}."""
    x0, x1 = alpha + lo_n * c - W, alpha + hi_n * c + W
    i0, i1 = bisect.bisect_left(lam, x0), bisect.bisect_right(lam, x1)
    ns = set()
    for x in lam[i0:i1]:
        n = round((x - alpha) / c)
        if abs(alpha + n * c - x) <= W and lo_n <= n <= hi_n:
            ns.add(n)
    return len(ns)


random.seed(161)
reach = kk[-1] - sum(kk[:-1])
for c in (2.5, 3.0, 7.0, 30.0):
    c2 = 2 * (4 * (c + W) / W) ** s
    c1 = (W / c) * (2 * c / (W * theta ** 2)) ** s
    worst_up = 0.0
    centres = [0.0] + [m * k for k in kk[:7] for m in (-1, 1)]
    for _ in range(3000):
        N = random.choice([1, 2, 3, 5, 8, 13, 50, 200, 1000, 3000])
        mu = random.choice(centres) + random.uniform(-3 * N * c, 3 * N * c)
        M = mu / c + random.uniform(-1, 1)
        alpha = random.uniform(0, c)
        assert abs(M * c) + (N + 2) * c < reach
        cnt = count(alpha, c, ceil(M - N), floor(M + N))
        worst_up = max(worst_up, cnt / (c2 * N ** s))
    ratios = []
    Nmin = 2 * (W + c) / c
    for N in (10, 30, 100, 300, 1000, 3000, 10000):
        if N < Nmin or N * c + 2 * c > reach:
            continue
        m = min(count(alpha, c, -N, N) for alpha in [i * c / 200 for i in range(200)])
        ratios.append((N, m / (c1 * N ** s)))
    print(f"  c={c}: s={s:.4f}, c_2={c2:.3f}, max count/(c_2 N^s) = {worst_up:.3f} (<=1: {worst_up <= 1}); "
          f"c_1={c1:.4f}, min over alpha of count/(c_1 N^s): "
          + ", ".join(f"N={N}:{q:.2f}" for N, q in ratios))

# ---------------------------------------------------------------- C
print("C. Proposition 8.8, non-concentration bound (exact)")


def mass_small(pieces, m, cs):
    """pieces: list of (u, v, d) with density d on [u, v]; returns P(||rho m|| < cs)."""
    tot = Fr(0)
    for u, v, d in pieces:
        n0, n1 = floor(u * m - cs), ceil(v * m + cs)
        for n in range(n0, n1 + 1):
            lo, hi = max(u, (n - cs) / m), min(v, (n + cs) / m)
            if hi > lo:
                tot += d * (hi - lo)
    return tot


worst = Fr(0)
for a, kappa in [(Fr(11, 2), Fr(1, 2)), (Fr(11, 2), Fr(1)), (Fr(6), Fr(3)), (Fr(51, 10), Fr(7, 3))]:
    dens = [
        [(a, a + kappa, 1 / kappa)],
        [(a, a + kappa / 4, Fr(5, 2) / kappa), (a + kappa / 4, a + kappa, Fr(1, 2) / kappa)],
    ]
    for pieces in dens:
        D = max(d for _, _, d in pieces)
        assert sum(d * (v - u) for u, v, d in pieces) == 1 and D * kappa >= 1
        cs = 1 / (4 * D * (kappa + 2))
        for m in range(1, 400):
            q = mass_small(pieces, m, cs)
            worst = max(worst, q)
print(f"  max P(||rho m|| < c_*) over tested laws and 1 <= m < 400: {float(worst):.4f} (<= 1/2: {worst <= Fr(1, 2)})")
