# Curated by Paata Ivanisvili
"""Linearized perimeter operator at the ellipsoid of revolution with squared semi-axes (1,1,b), in the coordinates y of the unit sphere:
T_b f(v) = int_{v^perp} f(y) (b+(1-b)(y_3^2+v_3^2))^{-3/2} dphi   (up to a positive factor depending on v).
T_b is symmetric; mode m: f = g(y_3) e^{i m theta}.  Matrix in the basis of normalized associated Legendre functions, l = m, m+2, ... (or m+1, ...)
Floating point exploration only."""
import numpy as np, sys


def legendre_table(m, L, x):
    """normalized associated Legendre functions Pbar_l^m(x), int_{-1}^1 Pbar^2 = 1, l=m..L (rows)"""
    P = np.zeros((L - m + 1, len(x))); c = 0.5
    for k in range(1, m + 1): c *= (2 * k + 1) / (2 * k)
    P[0] = np.sqrt(c) * (1 - x ** 2) ** (m / 2)
    if L > m: P[1] = np.sqrt(2 * m + 3) * x * P[0]
    for l in range(m + 2, L + 1):
        a = np.sqrt((4 * l * l - 1) / (l * l - m * m)); b = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
        P[l - m] = a * (x * P[l - m - 1] - b * P[l - m - 2])
    return P


def matrix(b, m, L, na=None, nph=None):
    na = na or 3 * L; nph = nph or 8 * L
    x, w = np.polynomial.legendre.leggauss(na)          # x = cos(alpha) = v_3
    ph = (np.arange(nph) + .5) * 2 * np.pi / nph; s = np.sqrt(1 - x ** 2)
    y3 = s[:, None] * np.sin(ph); e = (-x[:, None] * np.sin(ph) + 1j * np.cos(ph)) / np.sqrt(1 - y3 ** 2)
    F = (b + (1 - b) * (y3 ** 2 + x[:, None] ** 2)) ** -1.5 * (e ** m).real * 2 * np.pi / nph
    st = 0 if m % 2 == 0 else 1
    Pv = legendre_table(m, L, x)[st::2]; Py = legendre_table(m, L, y3.ravel())[st::2]
    K = Py.reshape(len(Py), na, nph); G = np.einsum('laf,af->la', K, F)
    return np.einsum('ka,la,a->kl', Pv, G, w)


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for m in range(0, 9):
        for b in (1, .5, .25, .1, .05, .02, 2, 4, 10, 20, 50):
            A = matrix(b, m, L + m); lam = np.linalg.eigvalsh((A + A.T) / 2); lam = lam[np.argsort(-abs(lam))]
            print("m=%d b=%6.3f asym %.1e  leading eigenvalues" % (m, b, abs(A - A.T).max()), " ".join("%+.4f" % t for t in lam[:9]), flush=True)
