# Curated by Paata Ivanisvili
"""End-to-end test of the localization (Lemmas 1-3) of constructor_A.md, in dimension one, where large N is possible.

g = 1_R, R = {k in Z : {k theta} < F(k/N)}. The proof says: near xi = -m theta the transform of g is, up to small errors, that of
c_m(k) = (1-e(-mF(k/N)))/(2 pi i m), and these pieces are disjoint for m <= N^c. Compared here: the integral of |g^| over |xi+m theta| < r and
the same integral for c_m around 0, r = 1/512; then the sum of the pieces against the full norm.
Also: the numbers of Section 8, item 4 of constructor_A.md (delta = 1/2000), and Beatty sets (remark of the auditor).
Run: nice -n 10 python3 pieces.py > pieces.out"""
import numpy as np
from scipy import fft as sfft

rng = np.random.default_rng(7)
trap = lambda x: np.clip(2 - 2 * np.abs(x), 0, 1)
bumpy = lambda x: np.clip(np.where(np.abs(x) < .3, 1, 1.15 - .5 * np.abs(x) + .35 * np.abs(((3 * x) % 1) - .5)), 0, 1) * np.clip(8 - 5 * np.abs(x), 0, 1)

for gn, ga in (("golden", (5 ** .5 - 1) / 2), ("2^(1/3)", 2 ** (1 / 3) - 1)):
    for Fn, F in (("trapezoid", trap), ("bumpy", bumpy)):
        for p in (14, 18):
            N = 2 ** p
            k = np.arange(-2 * N, 2 * N + 1)
            f = F(k / N)
            g = (np.mod(k * ga, 1.0) < f).astype(np.complex64)
            n = 2 ** (p + 5)
            X = np.abs(sfft.fft(g, n))
            full = X.mean()
            r = n // 512
            tot, worst, rows = 0.0, 0.0, []
            for m in range(1, 41):
                c = (1 - np.exp(-2j * np.pi * m * f)) / (2j * np.pi * m)
                Y = np.abs(sfft.fft(c.astype(np.complex64), n))
                pred = (Y[:r].sum() + Y[-r:].sum()) / n
                j0 = int(round((m * ga % 1.0) * n))
                idx = np.arange(j0 - r, j0 + r) % n
                act = X[idx].sum() / n
                tot += act
                worst = max(worst, abs(act - pred) / pred)
                if m in (1, 2, 5, 13, 40):
                    rows.append("m=%d: %.4f/%.4f" % (m, act, pred))
            print("theta=%-8s F=%-9s N=2^%d: measured/predicted pieces %s; largest relative error for m<=40: %.3f; sum of the 40 pieces %.3f, full norm %.3f"
                  % (gn, Fn, p, "  ".join(rows), worst, tot, full))

print("Section 8, item 4 (trapezoid, delta=1/2000), mean of ||1-w_t||_A over 200 random t in [T,2T]:")
x = np.arange(-4000, 4001) / 2000
row = []
for T in (4, 16, 64, 256, 1024, 4096):
    row.append(np.mean([np.abs(sfft.fft(1 - np.exp(2j * np.pi * t * trap(x)), 2 ** 17)).mean() for t in rng.uniform(T, 2 * T, 200)]))
print("  T=4,16,64,256,1024,4096: " + " ".join("%.2f" % v for v in row) + "   (constructor: 6.8 8.7 10.6 11.8 11.1 11.2)")

print("Beatty sets {1<=k<=N: {k g+b}<rho}: smallest ratio ||.||/(log N)^2 over ALL N in a window (not only special N)")
for gn, ga in (("golden", (5 ** .5 - 1) / 2), ("sqrt2-1", 2 ** .5 - 1), ("e-2", np.e - 2), ("Chen-type [0;8,2,72,2,...]", 1 / (8 + 1 / (2 + 1 / (8 * 17 + 1 / (2 + 1 / 40000.)))))):
    out = []
    for lo in (2 ** 8, 2 ** 12, 2 ** 16):
        Ns = np.unique(np.round(lo * 2 ** (np.arange(0, 1, 1 / 60))).astype(int))
        best = 9.0
        for N in Ns:
            k = np.arange(1, N + 1)
            v = np.abs(sfft.fft((np.mod(k * ga + .3, 1.0) < ga).astype(np.float32), 2 ** int(np.ceil(np.log2(8 * N))))).mean() / np.log(N) ** 2
            best = min(best, v)
        out.append("%.4f" % best)
    print("  gamma=%-28s min over 60 values of N in [2^8,2^9], [2^12,2^13], [2^16,2^17]: %s" % (gn, " ".join(out)))
