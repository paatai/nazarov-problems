# Curated by Paata Ivanisvili
# Hostile audit A of N132: illustration of addition (S1): a genuine SET E in T^3 with mu(E) = m and small nonconstant Fourier coefficients whose
# cross matrix (chi_E^(u-v)) has a large singular value in every block of the grids of Proposition B.
# Multiplier: Phi_1 = m (1 + Re W)/(2 Phi^(0)), W = e_p(x1 x2/x3) on the half cells x/p + [-1/(4p),1/(4p))^3, 0 elsewhere.
# E: each of the (2 p s)^3 small cubes is taken with probability Phi_1 (independent).  usage: python3 sets_S1.py p s m
import sys
import numpy as np
p, s, m = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = np.random.default_rng(1)
n = 2 * p * s                                            # grid of small cubes, side 1/n; a half cell consists of s small cubes per direction
idx = np.arange(n); shift = s // 2                        # half cell number q covers [q/(2p) - 1/(4p), q/(2p) + 1/(4p)); even q = 2x is a cell of W
q = ((idx + shift) // s) % (2 * p)
x = np.where(q % 2 == 0, q // 2, -1)
inv = np.array([0] + [pow(int(c), -1, p) for c in range(1, p)])
cos = np.cos(2 * np.pi * np.arange(p) / p)
P = np.empty((n, n, n), np.float32)
for i3 in range(n):
    if x[i3] > 0:
        ph = np.outer(np.maximum(x, 0), np.maximum(x, 0)) % p * inv[x[i3]] % p
        P[:, :, i3] = np.where((x[:, None] >= 0) & (x[None, :] >= 0), cos[ph], 0)
    else:
        P[:, :, i3] = 0
P = (1 + P) / 2; P *= m / P.mean()
E = rng.random((n, n, n), np.float32) < P
c = np.fft.fftn(E.astype(np.float32)) / n ** 3
k1 = np.fft.fftfreq(n, 1 / n)
cell = np.where(k1 == 0, 1, (1 - np.exp(-2j * np.pi * k1 / n)) / np.where(k1 == 0, 1, 2j * np.pi * k1 / n))
c *= cell[:, None, None] * cell[None, :, None] * cell[None, None, :]
# the grid is shifted by shift/n against the half cells: a translation, i.e. unimodular factors e(k.shift/n), irrelevant for |c| and singular values
mu = c[0, 0, 0].real; a = np.abs(c); a[0, 0, 0] = 0
t = np.arange(p); tops = []
for l in range(1, p):
    V = np.stack([t, l * t % p, l * t * t % p], 1); U = np.stack([(-t[1:]) % p, l * t[1:] % p, l * t[1:] ** 2 % p], 1)
    k = U[:, None, :] - V[None, :, :]
    tops.append(np.linalg.svd(c[k[..., 0] % n, k[..., 1] % n, k[..., 2] % n], compute_uv=False)[0])
print("Curated by Paata Ivanisvili\np = %d, %d^3 small cubes, mu(E) = %.4f, largest nonconstant |chi_E^| = %.5f (1/(16p) = %.5f), top singular value of the %d blocks: min %.4f max %.4f; claim min(m,1-m)/70 = %.4f"
      % (p, n, mu, a.max(), 1 / (16 * p), p - 1, min(tops), max(tops), min(m, 1 - m) / 70))
