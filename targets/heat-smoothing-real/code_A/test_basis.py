"""Sanity checks: Krawtchouk values vs high precision, eigen-relations, agreement with brute force."""
import numpy as np
import mpmath as mp
from itertools import combinations
from math import comb
from hs_common import krawtchouk_values, krawtchouk_basis, SymTail, GenTail, values, normp

# 1. float recurrence vs exact (mpmath, 120 digits) for n = 100 and 300: relative error per entry
mp.mp.dps = 150
for n in [100, 300]:
    V = krawtchouk_values(n)
    js = [0, 1, 5, n // 4, n // 2, n - 1]
    ms = [0, 3, 10, n // 3, n // 2, n - 2]
    worst = 0.0
    for jj in js:
        for mm in ms:
            # K_m(j) = sum_i (-1)^i C(j,i) C(n-j,m-i)
            K = mp.mpf(0)
            for i in range(0, min(jj, mm) + 1):
                K += (-1) ** i * mp.binomial(jj, i) * mp.binomial(n - jj, mm - i)
            k = K / mp.sqrt(mp.binomial(n, mm))
            # compare relative to the natural scale of row j: max_m |k_m(j)| (oscillatory entries can vanish)
            scale = max(abs(V[jj, :]).max(), 1.0)
            worst = max(worst, float(abs(k - V[jj, mm])) / scale)
    print(f"n={n}: max |error|/rowscale over sample = {worst:.2e}")

# 2. orthogonality with weights for n = 300 (in log-safe form)
n = 300
U, w, m = krawtchouk_basis(n)
print("n=300 orthogonality err:", np.abs(U.T @ U - np.eye(n + 1)).max())

# 3. Ehrenfest eigen-relation in relative row scale
for n in [60, 300]:
    V = krawtchouk_values(n)
    j = np.arange(n + 1)
    def lap(F):
        out = j / 2 * (F - np.roll(F, 1)) + (n - j) / 2 * (F - np.roll(F, -1))
        return out
    err = 0
    for k in [0, 1, 2, n // 3, n // 2, n - 3]:
        r = lap(V[:, k]) - k * V[:, k]
        err = max(err, (np.abs(r) / (1 + np.abs(V).max(axis=1)) / n).max())
    print(f"n={n}: eigen relation err (row-scaled) {err:.2e}")

# 4. brute force n = 6
n = 6
V = krawtchouk_values(n)
err = 0
for jj in range(n + 1):
    x = np.array([-1] * jj + [1] * (n - jj))
    for mm in range(n + 1):
        val = sum(np.prod(x[list(S)]) for S in combinations(range(n), mm)) / np.sqrt(comb(n, mm))
        err = max(err, abs(val - V[jj, mm]))
print("brute force Krawtchouk err n=6:", err)

# 5. symmetric function as a general function
n, d, p = 6, 2, 3.0
S = SymTail(n, d)
G = GenTail(n, d)
rng = np.random.default_rng(0)
c = rng.standard_normal(S.dim)
F = values(S, c)
jcount = (G.x == -1).sum(1)
f = F[jcount]
print("norm sym vs general:", normp(S, F, p), (np.mean(np.abs(f) ** p)) ** (1 / p))
a = np.linalg.lstsq(G.V, f, rcond=None)[0]
print("f in general tail space:", np.abs(G.V @ a - f).max())
DFs = values(S, c, S.lev)
DFg = G.V @ (G.lev * a)
print("Delta agrees:", np.abs(DFs[jcount] - DFg).max())
