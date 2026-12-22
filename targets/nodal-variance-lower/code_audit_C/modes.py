# Curated by Paata Ivanisvili
"""Lemma 4.1 of constructor_A3.md: size of the Fourier-Bessel modes (c), Hilbert-Schmidt norm of the cross-correlation
matrix (d), and the entrywise bound |<e_i^x, e_i'^y>| <= C (1+|i|)(1+|i'|) D^(-1/2) used for the sharper upper bound."""
import numpy as np
from scipy.special import jv


def small_d(n, betas):
    """Wigner matrices d^n(beta) by diagonalising J_y (real orthogonal matrices exp(-i beta J_y))"""
    m = np.arange(-n, n + 1)
    c = np.sqrt(n * (n + 1.0) - m[:-1] * (m[:-1] + 1.0)) / 2
    Jy = np.zeros((2 * n + 1, 2 * n + 1), complex)
    Jy[np.arange(1, 2 * n + 1), np.arange(2 * n)] = -1j * c
    Jy[np.arange(2 * n), np.arange(1, 2 * n + 1)] = 1j * c
    w, V = np.linalg.eigh(Jy)
    w = np.round(w)
    for b in betas:
        yield b, ((V * np.exp(-1j * b * w)) @ V.conj().T).real


print("(c), n = infinity: sup r J_k^2 and inf (1/r) int_r^2r J_k^2 t dt over r >= 8k+10")
for k in (0, 1, 2, 5, 10, 30):
    r = np.linspace(8 * k + 10, 8 * k + 600, 60000)
    w = r * jv(k, r) ** 2
    I = np.concatenate([[0], np.cumsum((w[1:] + w[:-1]) / 2) * (r[1] - r[0])])
    R = r[r <= r[-1] / 2]
    q = (np.interp(2 * R, r, I) - np.interp(R, r, I)) / R
    print("  k=%d: sup %.4f (2/pi = %.4f), inf %.4f (1/pi = %.4f)" % (k, w.max(), 2 / np.pi, q.min(), 1 / np.pi))

print("(d), n = infinity: HS norm of R divided by m D^(-1/2); entrywise constant")
N = 1 << 13
th = 2 * np.pi * np.arange(N) / N
for m in (1, 2, 4, 8, 16):
    for D in (100 * (m + 2), 1000 * (m + 2) if m < 8 else 300 * (m + 2)):
        F = np.fft.fft(np.exp(-1j * D * np.cos(th))) / N          # Fourier coefficients, <E_k, E_k'> up to phases = J_{k-k'}(D)
        k = np.arange(-m, m + 1)
        M = np.abs(F[(k[:, None] - k[None]) % N])
        print("  m=%d D=%d: %.4f" % (m, D, np.sqrt((M ** 2).sum()) / (m * D ** -0.5)))

print("(d), finite n: the same with Wigner matrices")
for n in (60, 200):
    nu = np.sqrt(n * (n + 1.0)); out = []
    ms = (1, 2, 3)
    top = np.pi * nu / 2
    Ds = np.linspace(20, top, 25)
    worst = {m: 0 for m in ms}; ent = 0
    k = np.arange(-n, n + 1)
    for b, d in small_d(n, np.concatenate([np.linspace(1, 20, 20), Ds]) / nu):
        D = b * nu
        ent = max(ent, (np.abs(d) / ((1 + np.abs(k))[:, None] * (1 + np.abs(k))[None])).max() * np.sqrt(D))
        if D >= 20:
            for m in ms:
                s = d[n - m:n + m + 1, n - m:n + m + 1]
                worst[m] = max(worst[m], np.sqrt((s ** 2).sum()) / (m * D ** -0.5))
    print("  n=%d: max over 20 <= D <= pi nu/2 of HS/(m D^-1/2):" % n, {m: round(v, 3) for m, v in worst.items()},
          " entrywise constant (all k,k', D>=1): %.3f" % ent)
