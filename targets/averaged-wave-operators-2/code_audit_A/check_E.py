"""Curated by Paata Ivanisvili.  Hostile audit of supplement_E.md (N013): the classical Cantor measure.

1. S_m = int_{1/2}^{3^m/2} D(u) du/u -> log 2 (exact sums of logarithms).
2. Step 2, exact arithmetic: all strings (d_1..d_n); value of D(3^i t) on the whole interval of a non-exceptional string equals d_i; number of
   exceptional pairs of cells per word v, compared with 4(3^i+1)2^(i+1); number of zeros among d_(i+1)..d_n of the exceptional strings.
3. ||hat Theta||_{L^1} for the functions of Step 2, compared with 2^n.
4. Steps 1 and 4 on the Cantor set with K digits, random antisymmetric X: (E2), B_n = sum of the levels, the splitting B_n = sum b + T_m, Bessel.
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_E.py
"""
from fractions import Fraction as Fr
from itertools import product
import numpy as np

near = lambda u: (2 * u.numerator + u.denominator) // (2 * u.denominator)                      # integer next to u (upper one at half integers)
D3 = lambda k: (k + 1) % 3 - 1
S = 0.0; out = []
for i in range(0, 13):
    k = np.arange((3 ** i + 1) // 2, (3 ** (i + 1) - 1) // 2 + 1)                                # integers whose cell (k-1/2, k+1/2) lies in (3^i/2, 3^(i+1)/2)
    S += (((k + 1) % 3 - 1) * np.log((2 * k + 1) / (2 * k - 1))).sum(); out.append(S)
print("1. S_m, m=1..13:", " ".join(f"{s:.6f}" for s in out), " log 2 =", round(np.log(2), 6))

print("2. exceptional pairs of cells per word v (constant in n), the bound of the proof, max number of zeros among d_(i+1)..d_n")
for i in range(0, 4):
    row = []; zmax = 0; bad = 0
    for n in range(i + 1, 10):
        cnt = 0; jumps = [Fr(2 * k + 1, 2 * 3 ** i) for k in range((3 ** i - 1) // 2, (3 ** (i + 1) - 1) // 2 + 1)]; assert jumps[0] == Fr(1, 2) and jumps[-1] == Fr(3, 2) and len(jumps) == 3 ** i + 1
        J = np.array([int(t * 2 * 3 ** n) for t in jumps])                                        # in units 3^-n / 2
        for d in product((-1, 0, 1), repeat=n):
            tc = 2 * (3 ** n + sum(x * 3 ** (n - m) for m, x in enumerate(d, 1)))
            if np.abs(J - tc).min() < 3:                                                          # the interval meets the open eps-neighbourhood of a jump
                cnt += 2 ** d.count(0); zmax = max(zmax, d[i:].count(0))
            else:
                want = d[i - 1] if i else 1
                for s in (-1, 1): bad += D3(near(Fr(tc * 10 + 9 * s, 20 * 3 ** n) * 3 ** i)) != want
        row.append(cnt)
    print(f"   i={i}: n={i + 1}..9: {row}  bound {4 * (3 ** i + 1) * 2 ** (i + 1)}  zeros <= {zmax}  wrong values of D: {bad}")

print("3. ||hat Theta||_1 and 2^-n ||hat Theta||_1")
for i in (0, 1, 2):
    row = []
    for n in range(i + 1, i + 8):
        eps = 3.0 ** -n; M = 2 ** 19; s = np.linspace(0, 8, M, endpoint=False); q = np.zeros(M); inside = (s > .5) & (s < 1.5); u = np.floor(3 ** i * s[inside] + .5).astype(int)
        q[inside] = (u + 1) % 3 - 1; w = max(3, int(eps / 2 / (s[1] - s[0]))); ker = np.hanning(2 * w + 1); ker /= ker.sum(); q = np.convolve(q, ker, "same")
        full = np.concatenate([q, [0], -q[:0:-1]]); F = np.fft.fft(full) * (s[1] - s[0]) / (2 * np.pi); row.append(np.abs(F).sum() * 2 * np.pi / 16)
    print(f"   i={i}: " + " ".join(f"{v:.2f}" for v in row) + "   |   " + " ".join(f"{v / 2 ** (n):.3f}" for n, v in zip(range(i + 1, i + 8), row)))

K = 9; N = 2 ** K; rng = np.random.default_rng(3); w = np.array([[(p >> (K - 1 - b)) & 1 for b in range(K)] for p in range(N)]).T.astype(float)
X = rng.normal(size=(N, N)); X = X - X.T; X /= np.linalg.norm(X, 2)                              # orthonormal coordinates: 1 = N^(-1/2)(1,..,1)
one = np.ones(N) / N ** .5; idx = np.arange(N); lev = np.zeros((N, N), int)
for l in range(1, K + 1): lev[((idx[:, None] ^ idx[None, :]) >> (K - l)) == 1] = l
j = 2; ph = (1 + w[0] - 2 * w[1]); err = [0, 0, 0]; f = lambda A, g: (g * one) @ (A @ one)
Xl = {l: X * (lev == l) for l in range(1, K + 1)}; Q = {l: Xl[l] * (w[l - 1][:, None] == 1) for l in Xl}
b = lambda l, i: f(w[l + i - 1][:, None] * Q[l] - Q[l] * w[l + i - 1][None, :], ph)
for n in range(j, K + 1):
    B = f(X, ph * (w[n - 1] - .5)); err[0] = max(err[0], abs(B - sum(f(Xl[l], ph * (w[n - 1] - .5)) for l in range(1, n + 1))))
    for l in range(j + 1, n + 1): err[1] = max(err[1], abs(f(Xl[l], ph * (w[n - 1] - .5)) - b(l, n - l)))
    for m in range(1, n - j + 1):
        Tm = sum(f(Xl[l], ph * (w[n - 1] - .5)) for l in range(1, n - m + 1)); err[2] = max(err[2], abs(B - sum(b(n - i, i) for i in range(m)) - Tm))
k = 3; H = sum(Xl[l] for l in range(1, k + 1)) @ one; bes = sum(((H * ph) @ (one * (w[k + m - 1] - .5))) ** 2 for m in range(1, K - k + 1))
print(f"4. K={K}: errors in B_n = sum of levels {err[0]:.0e}, (E2) {err[1]:.0e}, splitting {err[2]:.0e}; Bessel: {bes:.2e} <= {np.linalg.norm(H * ph) ** 2 / 4:.2e} <= {np.abs(ph).max() ** 2:.0f}")
