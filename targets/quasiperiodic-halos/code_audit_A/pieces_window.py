# Curated by Paata Ivanisvili
"""Is the excess (measured - predicted) in pieces.py leakage from far frequencies m' theta inside the fixed window? Then it must be
proportional to the radius r of the window. N = 2^20, trapezoid, theta golden; m <= 40."""
import numpy as np
from scipy import fft as sfft
ga = (5 ** .5 - 1) / 2
N = 2 ** 20
k = np.arange(-N, N + 1)
f = np.clip(2 - 2 * np.abs(k / N), 0, 1)
g = (np.mod(k * ga, 1.0) < f).astype(np.complex64)
n = 2 ** 24
X = np.abs(sfft.fft(g, n))
res = {R: [] for R in (512, 2048, 8192, 32768)}
for m in range(1, 41):
    Y = np.abs(sfft.fft(((1 - np.exp(-2j * np.pi * m * f)) / (2j * np.pi * m)).astype(np.complex64), n))
    j0 = int(round((m * ga % 1.0) * n))
    for R in res:
        r = n // R
        res[R].append((X[np.arange(j0 - r, j0 + r) % n].sum() / n, (Y[:r].sum() + Y[-r:].sum()) / n))
print("full norm %.3f = %.4f (log N)^2" % (X.mean(), X.mean() / np.log(N) ** 2))
for R, v in res.items():
    d = np.array([a - b for a, b in v]); p = np.array([b for a, b in v])
    print("window radius 1/%-6d: mean excess %.5f, max |excess| %.5f; pieces m=1,5,40 measured/predicted: %s; sum of 40 predicted pieces %.3f"
          % (R, d.mean(), np.abs(d).max(), "  ".join("%.4f/%.4f" % v[i - 1] for i in (1, 5, 40)), p.sum()))
