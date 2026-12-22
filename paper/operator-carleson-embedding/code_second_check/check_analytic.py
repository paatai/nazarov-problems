"""Side question to item (B): a rank one density phi phi^* (1-|z|^2) dA with ANALYTIC phi and the loss log^2 d.

phi(z) = sum_{j<l<=d} n_l/(l-j) z^(n_l+n_j) e_j,  n_j = 4*16^(j-1).
int |z^a|^2 (1-|z|^2) dA = 1/((a+1)(a+2)).

(1) int (d mu f0,f0) = (1/d) sum_l sum_{i,j<l} n_l^2/((l-i)(l-j)(a+1)(a+2)), a=n_l+n_i+n_j   (different l are orthogonal)
    hand bound: >= (7/(10 d)) sum H_{l-1}^2
(2) C(conj mu) = norm^2 of f -> sum_j f_j phi_j into L^2((1-|z|^2)dA); hand bound (16/15)(pi^2+(16/15)(pi^2/6)) = 12.40
"""
import numpy as np
from math import pi, log


def n(j):
    return 4.0 * 16.0 ** (np.asarray(j, dtype=float) - 1)


def H(m):
    return float(sum(1.0 / s for s in range(1, m + 1)))


print("== (1) value of int (d mu f0,f0)")
for d in (2, 3, 5, 10, 20, 40, 80):
    J = n(np.arange(1, d + 1))
    tot = 0.0
    for l in range(2, d + 1):
        c = 1.0 / (l - np.arange(1, l))
        a = J[l - 1] + J[: l - 1, None] + J[None, : l - 1]
        tot += np.sum(np.outer(c, c) * (J[l - 1] / (a + 1)) * (J[l - 1] / (a + 2)))
    tot /= d
    hb = 0.7 / d * sum(H(l - 1) ** 2 for l in range(2, d + 1))
    print(f"   d={d:3d}: value {tot:9.4f}, hand bound {hb:9.4f}, value/log^2 d = {tot / log(d) ** 2:.4f}")

print("\n== (1') the same value by brute force quadrature, small exponents (1,3,9), d=3")
nn = [1, 3, 9]
d = 3
x, w = np.polynomial.legendre.leggauss(80)
r = (x + 1) / 2
wr = w / 2 * 2 * r * (1 - r ** 2)
th = np.exp(2j * pi * np.arange(64) / 64)
I = 0.0
for rr, ww in zip(r, wr):
    z = rr * th
    phi = [sum(nn[l - 1] / (l - j) * z ** (nn[l - 1] + nn[j - 1]) for l in range(j + 1, d + 1)) + 0 * z for j in range(1, d + 1)]
    f0 = [z ** nn[j] / np.sqrt(d) for j in range(d)]
    I += ww * np.mean(np.abs(sum(f0[j] * np.conj(phi[j]) for j in range(d))) ** 2)
S = 0.0
for l in range(2, d + 1):
    for i in range(1, l):
        for j in range(1, l):
            a = nn[l - 1] + nn[i - 1] + nn[j - 1]
            S += nn[l - 1] ** 2 / ((l - i) * (l - j) * (a + 1) * (a + 2)) / d
print("   quadrature", I, " formula", S)

print("\n== (2) C(conj mu) by power iteration on polynomials of degree <= S")
rng = np.random.default_rng(3)
for d, S in ((2, 4096), (3, 32768), (4, 400000)):
    nn = [int(4 * 16 ** (j - 1)) for j in range(1, d + 1)]
    L = S + 1 + 2 * nn[-1]
    q = np.arange(L, dtype=float)
    wq = 1.0 / ((q + 1) * (q + 2))
    f = rng.normal(size=(d, S + 1))
    f /= np.sqrt((f ** 2).sum())
    lam = 0.0
    for it in range(400):
        g = np.zeros(L)
        for l in range(2, d + 1):
            for j in range(1, l):
                s = nn[l - 1] + nn[j - 1]
                g[s:s + S + 1] += nn[l - 1] / (l - j) * f[j - 1]
        g *= wq
        h = np.zeros_like(f)
        for l in range(2, d + 1):
            for j in range(1, l):
                s = nn[l - 1] + nn[j - 1]
                h[j - 1] += nn[l - 1] / (l - j) * g[s:s + S + 1]
        new = float(np.sqrt((h ** 2).sum()))
        f = h / new
        if abs(new - lam) < 1e-10 * new:
            break
        lam = new
    print(f"   d={d}: C(conj mu) ~ {new:.5f} (iterations {it + 1}); hand bound {(16 / 15) * (pi ** 2 + (16 / 15) * pi ** 2 / 6):.4f}")
