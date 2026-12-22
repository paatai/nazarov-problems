# Curated by Paata Ivanisvili
# Lemmas 3.2, 3.3 (correlations of the modes at two points, also near the antipode) and Proposition 5.1(b)
# for functionals whose fourth chaos is explicit.  t_kl is computed as exp(theta*A) with the tridiagonal generator.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss


def tmatrix(n):
    """returns theta -> t = (t_kl)_{|k|,|l|<=n}, from d/dtheta E_l^y and L_e E_k = -(i/2)(alpha_{k+1}E_{k+1}+alpha_k E_{k-1})"""
    k = np.arange(-n, n + 1)
    al = np.sqrt((n + k[1:]) * (n - k[1:] + 1.0))            # alpha_k, k = -n+1..n
    J = np.zeros((2 * n + 1, 2 * n + 1)); i = np.arange(2 * n)
    J[i, i + 1] = J[i + 1, i] = al / 2                        # J_x in the basis of J_z
    w, V = np.linalg.eigh(J)
    ph = 1j ** k                                              # turns J_x into J_y: real matrix
    def t(theta, K):
        s = slice(n - K, n + K + 1)
        M = (V[s] * np.exp(1j * theta * w)) @ V[s].T
        return np.conj(ph[s])[:, None] * M * ph[s][None, :]
    return t, k


def legendre(n, th):
    x = np.cos(th); p0, p1 = np.ones_like(x), x
    for m in range(2, n + 1):
        p0, p1 = p1, ((2 * m - 1) * x * p1 - (m - 1) * p0) / m
    dp = n * (p0 - x * p1) / np.maximum(1 - x * x, 1e-300)
    return p1, dp


for n in (9, 60, 400):
    t, _ = tmatrix(n); nu = np.sqrt(n * (n + 1)); worst_rec = worst33 = 0; w1 = w2 = 0; w2anti = 0
    ths = np.concatenate([np.linspace(0.3 / n, np.pi - 0.3 / n, 41), np.pi - np.array([1.2, 2, 5, 20]) / nu])
    for th in ths:
        K = min(n, 12); T = t(th, K); assert np.abs(T.imag).max() < 1e-9; T = T.real; c, s = np.cos(th), np.sin(th)
        kk = np.arange(-K, K + 1); a = lambda k: np.sqrt(np.maximum((n + k) * (n - k + 1.0), 0))
        p, dp = legendre(n, th); l0, l1 = p, s * dp / nu
        # signs: compare with (3.3)
        z = K
        worst33 = max(worst33, abs(T[z, z] - l0), abs(T[z + 1, z] - l1), abs(T[z, z + 1] + l1), abs(T[z + 1, z + 1] - (l0 + (1 - c) / (nu * s) * l1)))
        k = kk[1:-1]
        lhs = .5 * (a(k + 1)[:, None] * T[2:, :] + a(k)[:, None] * T[:-2, :]); rhs = (k[:, None] * c - kk[None, :]) / s * T[1:-1, :]
        worst_rec = max(worst_rec, np.abs(lhs - rhs).max() / n)
        D = nu * s
        if D >= 1:
            om = l0 - 1j * l1
            for K1 in (1, 2, 4, 8, 12):
                if K1 <= K and K1 * K1 <= 0.5 * D:
                    q = slice(z - K1, z + K1 + 1); m = kk[q][:, None] - kk[q][None, :]
                    varpi = (om * 1j ** m).real
                    w1 = max(w1, np.abs(T[q, q]).max() * D ** .5); e = np.abs(T[q, q] - varpi).max() * D ** 1.5 / K1 ** 2
                    w2 = max(w2, e); w2anti = max(w2anti, e if th > 3 else 0)
    print(f'n={n}: (3.3) error {worst33:.1e}, recurrence error {worst_rec:.1e}, max|t|D^1/2 = {w1:.3f}, max|t-varpi|D^3/2/K^2 = {w2:.3f} (near the antipode {w2anti:.3f})', flush=True)


def var4(n, which):
    """exact variance of the fourth chaos of int |a_1|^4 = int |grad f|^4 (b=1), of int f^2 |a_1|^2 (b=1/3), of int H_4(f) (b=1)"""
    t, _ = tmatrix(n); nu2 = n * (n + 1.0); x, w = leggauss(4 * n + 8); tot = 0
    for xi, wi in zip(x, w):
        T = t(np.arccos(xi), 1).real
        r = lambda k, l: T[k + 1, l + 1]                      # E a_k(x) conj a_l(y)
        # real coordinates: a_0, and a_1 = (p + i q)/sqrt2, p, q standard normal; a_{-1} = -conj a_1
        C = np.array([[r(0, 0), 0, 0], [0, 0, 0], [0, 0, 0]], float)
        r11, r1m = r(1, 1), -r(1, -1)                         # E a_1 conj b_1, E a_1 b_1
        C[1, 1] = r11 + r1m; C[2, 2] = r11 - r1m              # E p p', E q q'
        C[0, 1] = np.sqrt(2) * r(0, 1); C[1, 0] = np.sqrt(2) * r(1, 0)
        if which == 'H4':
            val = 24 * C[0, 0] ** 4
        elif which == 'grad4':                                # |a_1|^4 = (p^2+q^2)^2/4, Wick part
            val = (24 * C[1, 1] ** 4 + 24 * C[2, 2] ** 4 + 2 * 2 * 4 * C[1, 1] ** 2 * C[2, 2] ** 2 * 1.0 * 1) / 16
            val = 0.0
            mon = {(4, 0): .25, (2, 2): .5, (0, 4): .25}
            for (i, j), c1 in mon.items():
                for (i2, j2), c2 in mon.items():
                    if (i, j) == (i2, j2): val += c1 * c2 * fact(i) * fact(j) * C[1, 1] ** i * C[2, 2] ** j
        else:                                                 # f^2 |a_1|^2 = a_0^2 (p^2+q^2)/2
            val = mixed(C)
        tot += wi * val
    return 4 * np.pi * nu2 * 2 * np.pi * nu2 * tot


fact = lambda m: float(np.prod(np.arange(1, m + 1))) if m else 1.0


def mixed(C):
    """E :X^2 (Y^2+Z^2)/2: :X'^2 (Y'^2+Z'^2)/2: = sum over pairings"""
    from itertools import permutations
    v = 0.0
    for a in (1, 2):
        for b in (1, 2):
            L, Rr = (0, 0, a, a), (0, 0, b, b)
            v += .25 * sum(np.prod([C[L[i], Rr[p[i]]] for i in range(4)]) for p in permutations(range(4)))
    return v


print('exact Var J_4 int / n^2 against 576 b^2 log n: differences for n -> 2n should tend to 576 b^2 log 2')
for which, b in (('H4', 1.0), ('grad4', 1.0), ('mixed', 1 / 3)):
    v = [var4(n, which) / n ** 2 for n in (25, 50, 100, 200)]
    print(f'{which:6s} b={b:.3f}:', ' '.join(f'{(v[i+1]-v[i])/(576*b*b*np.log(2)):.4f}' for i in range(3)), flush=True)
