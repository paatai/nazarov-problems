# Curated by Paata Ivanisvili
"""Theorem 3 numerically: how small can the disturbance of the flow be made, as a function of the Fock norm N of P?
P = sum_k c_k z^{2k}/sqrt((2k)!)  (k <= KMAX), so N = |c|_2.  J = e^{z^2/2} + e^{-h-z^2/2} + P, target T_h (parameter n).
Regularised least squares for (P - phi)/T_h and its derivative on the two crests and close to them, up to |z| = L.
Reported (on |z| <= 9): main crest: max |U_x|; side crest: max outward gradient beyond |y| = sqrt(h).
Without correction (n = 1): max |U_x| = 0.107 for h = 2 and the outward gradient is 0.
Expected from duality (harmonic measure in the strip minus a disc): error about (log N)^{-1/n}: a very slow gain."""
import numpy as np
from math import lgamma

KMAX = 70


def Tlog(X, n, h):
    a = X / 2 + np.log1p(np.exp(-n * (X + h))) / n
    b = -h - X / 2 + np.log1p(np.exp(n * (X + h))) / n
    return np.where((X + h).real > 0, a, b)


def rows(Z, n, h, lead=None):
    X = Z * Z
    lt = Tlog(X, n, h)
    lz = np.log(Z)
    k = np.arange(KMAX + 1)
    lf = np.array([lgamma(2 * j + 1) / 2 for j in k])
    A = np.exp(2 * k[None, :] * lz[:, None] - lf[None, :] - lt[:, None])
    G = Z - 2 * Z / (1 + np.exp(np.clip(n * (X + h), -600, 600)))
    dA = A * (2 * k[None, :] / Z[:, None] - G[:, None])
    e1, e2 = np.exp(X / 2 - lt), np.exp(-h - X / 2 - lt)
    return A, dA, 1 - e1 - e2, -(e1 * (Z - G) + e2 * (-Z - G)), G


def solve(n, h, reg, wid=0.12, L=9.0):
    t = np.arange(0.02, L, 0.04)
    o = np.linspace(-wid, wid, 3)
    Z = np.concatenate([(t[:, None] + 1j * o[None, :]).ravel(), (o[:, None] + 1j * t[None, :]).ravel()])
    A, dA, b, db, _ = rows(Z, n, h)
    M = np.vstack([A, dA, np.sqrt(reg) * np.eye(KMAX + 1)])
    r = np.concatenate([b, db, np.zeros(KMAX + 1)])
    return np.linalg.lstsq(M, r, rcond=None)[0]


def adverse(c, n, h):
    t = np.arange(0.01, 9.0, 0.01)
    out = []
    for Z in (t + 0j, 1j * t):
        A, dA, b, db, G = rows(Z, n, h)
        e = A @ c - b                        # J/T - 1
        de = dA @ c - db
        g = np.conj(G + de / (1 + e)) - Z     # grad U_J
        out.append(np.abs(g.real).max() if Z[0].real else np.max(g.imag[t > np.sqrt(h)]))
    return out


if __name__ == "__main__":
    h = 2.0
    print("h = 2; no correction: main crest max|U_x| = %.4f" % np.max(2 * np.arange(0, 3, .001) / (1 + np.exp(np.arange(0, 3, .001) ** 2 + h))))
    for n in (1.5, 2, 3):
        print("n = %.1f, ideal max|U_x| of T_h: %.4f" % (n, np.max(2 * np.arange(0, 3, .001) / (1 + np.exp(n * (np.arange(0, 3, .001) ** 2 + h))))))
        for reg in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12):
            c = solve(n, h, reg)
            a = adverse(c, n, h)
            print("   reg=%.0e  N=%10.3e   main %.4f   side outward %.4f" % (reg, np.linalg.norm(c), *a))
