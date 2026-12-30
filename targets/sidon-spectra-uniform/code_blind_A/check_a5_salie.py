# Curated by Paata Ivanisvili
# Claim A5: Lambda = {(x,1/x)} in F_q^2, f(s,t) = sum_x (x/q) e((s x + t/x)/q).
# Checks R(Lambda) <= 2, f = 0 where st is a non-residue, and the size of the zero set.
import sys
import numpy as np

def legendre(q):
    chi = -np.ones(q, dtype=int)
    chi[0] = 0
    for a in range(1, q):
        chi[a * a % q] = 1
    return chi

def run(q):
    chi = legendre(q)
    x = np.arange(1, q)
    inv = np.array([pow(int(a), -1, q) for a in x])
    counts = {}
    for i in range(q - 1):
        for j in range(q - 1):
            if i != j:
                key = ((x[i] - x[j]) % q, (inv[i] - inv[j]) % q)
                counts[key] = counts.get(key, 0) + 1
    R = max(counts.values())
    coef = np.zeros((q, q), dtype=complex)
    coef[x, inv] = chi[x]
    f = np.fft.ifft2(coef) * q * q          # f(s,t) = sum coef(a,b) e((as+bt)/q)
    s, t = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    nonres = chi[(s * t) % q] == -1
    zero = np.abs(f) < 1e-7 * q
    print(q, "R =", R, " max|f| on {st non-residue} = %.1e" % np.abs(f[nonres]).max(),
          " measure of {st non-residue} = %.4f" % nonres.mean(),
          " measure of zero set = %.4f" % zero.mean(),
          " (q-1)^2/(2q^2) = %.4f" % ((q - 1) ** 2 / (2 * q * q)))

for q in [3, 5, 7, 11, 13, 31, 61, 101, 151]:
    run(q)
