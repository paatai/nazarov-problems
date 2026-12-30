# Curated by Paata Ivanisvili
"""Sections 15.1, 24, 25.3: numerical test (double precision, exact-degree quadrature) of the tensor identities, for random
symmetric trace-free tensors in dimensions n=3,4,5,6:  W_j, Hessian traces [D H4],[H4^2],[H4^3],[D H4^2],[H4^4], tau/v6 identity."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from math import factorial, pi
from itertools import permutations
rng = np.random.default_rng(5)


def quad(n, deg):
    """nodes, weights on S^{n-1}, exact for polynomials of degree <= deg"""
    from numpy.polynomial.legendre import leggauss
    if n == 2:
        m = deg + 2
        a = 2 * pi * np.arange(m) / m
        return np.stack([np.cos(a), np.sin(a)], 1), np.full(m, 1 / m)
    X, w = quad(n - 1, deg)
    from scipy.special import roots_gegenbauer
    t, wt = roots_gegenbauer(deg // 2 + 2, (n - 2) / 2)     # weight (1-t^2)^{(n-3)/2}
    wt = wt / wt.sum()
    pts = np.concatenate([np.concatenate([np.full((len(X), 1), a), np.sqrt(1 - a * a) * X], 1) for a in t])
    return pts, np.concatenate([b * w for b in wt])


def stf(n, j, terms=7):
    T = np.zeros((n,) * j)
    for _ in range(terms):
        q, _ = np.linalg.qr(rng.normal(size=(n, 2)))
        a = q[:, 0] + 1j * q[:, 1]
        c = rng.normal() + 1j * rng.normal()
        S = np.array(c)
        for _ in range(j):
            S = np.multiply.outer(S, a)
        T += S.real
    return T


def con(T, x, m):
    for _ in range(m):
        T = np.tensordot(T, x, axes=(0, 0))
    return T


def ell(j, n):
    return j * (j + n - 2)


def dd(j, n):
    p = 1.
    for i in range(j):
        p *= n + 2 * i
    return p


def rr(j, n):
    r = 1.
    for i in range(1, j, 2):
        r *= -i / (n + i - 2)
    return r


worst = 0


def chk(name, a, b, scale=1.):
    global worst
    e = abs(a - b) / max(abs(scale), 1e-30)
    worst = max(worst, e)
    assert e < 1e-8, (name, a, b)


def main():
    for n in (3, 4, 5, 6):
        P, w = quad(n, 14 if n < 6 else 14)
        for rep in range(2):
            T4, T6 = stf(n, 4), stf(n, 6)
            T4 /= 3; T6 /= 5
            X4 = (T4 ** 2).sum()
            L4 = rr(4, n) * dd(4, n) / (n ** 2 * 2)
            L6 = rr(6, n) * dd(6, n) / (n ** 3 * 24)
            acc = np.zeros(8)
            for x, ww in zip(P, w):
                M4 = con(T4, x, 2); M6 = con(T6, x, 4)
                p4, p6 = x @ M4 @ x, x @ M6 @ x
                Pi = np.eye(n) - np.outer(x, x)
                D = L4 * (Pi @ M4 @ Pi - p4 / 3 * Pi) + L6 * (Pi @ M6 @ Pi - p6 / 5 * Pi)
                H = L4 * M4
                z4 = L4 / 12 * p4
                H2 = H @ H
                acc += ww * np.array([z4 ** 2, np.sum(D * H), np.trace(H2), np.trace(H2 @ H), np.sum(D * H2), np.trace(H2 @ H2), np.sum(D * D), (L6 / 30 * p6) ** 2])
            W4 = ell(4, n) ** 2 * acc[0]
            chk("W4", W4, ell(4, n) ** 2 * rr(4, n) ** 2 * dd(4, n) / (n ** 4 * 24) * X4, W4)
            W6 = ell(6, n) ** 2 * acc[7]
            chk("Bochner", acc[6], W4 * (1 - (n - 2) / ell(4, n)) + W6 * (1 - (n - 2) / ell(6, n)), acc[6])
            A4 = T4.reshape(n * n, n * n); B4 = T4.reshape(n, n ** 3)
            u = np.trace(A4 @ A4 @ A4) / X4
            om = np.trace((B4 @ B4.T) @ (B4 @ B4.T)) / X4
            T44 = np.tensordot(T4, T4, axes=(3, 0))              # 6 indices
            v6 = np.sum(T6 * T44) / X4
            q4 = np.abs(np.linalg.eigvalsh(A4)).max()
            m2 = .75 / (1 - 6 / (n + 4) + 16 / ((n + 4) * (n + 6)))
            m3 = 4 * L4 * m2 / (n + 4); m4 = m2 * L4 ** 2 / (2 * (n + 4) * (n + 6))
            ph = lambda s: 1 - 10 / s + 36 / (s * (s + 2))
            chk("[DH]", acc[1] / W4, .75); chk("[H2]", acc[2] / W4, m2); chk("[H3]", acc[3] / W4, m3 * u, abs(m3 * u) + 1e-3)
            chk("[DH2]", acc[4] / W4, m3 * ph(n + 6) * u + 12 * L6 * m2 / ((n + 4) * (n + 6)) * ph(n + 8) * v6, 1)
            assert acc[5] / W4 <= m4 * (8 * om + 52 * q4 ** 2) * (1 + 1e-9)
            # tau identity for a density f = 1 + (deg 4) + (deg 6): E_mu |P[X^3]|^2 with E_mu X^{ox j} having STF parts T4, T6
            c4, c6 = dd(4, n) / (n ** 2 * 24), dd(6, n) / (n ** 3 * 720)
            PP = T4 / np.sqrt(X4)
            tau = 0
            for x, ww in zip(P, w):
                f = 1 + c4 * con(T4, x, 4) + c6 * con(T6, x, 6)
                tau += ww * f * n ** 3 * np.sum(con(PP, x, 3) ** 2)
            chk("tau", v6, tau - 9 * n / (n + 8) * u - 6 * n ** 2 / ((n + 2) * (n + 4)), abs(tau) + 1)
            # E |P[X^2]|^2 = 2n/(n+2)+u
            s2 = sum(ww * (1 + c4 * con(T4, x, 4) + c6 * con(T6, x, 6)) * n ** 2 * np.sum(con(PP, x, 2) ** 2) for x, ww in zip(P, w))
            chk("A2", s2, 2 * n / (n + 2) + u, 1)
            # omega = |E P_3 X^T|^2
            M = sum(ww * (1 + c4 * con(T4, x, 4) + c6 * con(T6, x, 6)) * n ** 2 * np.outer(con(PP, x, 3), x) for x, ww in zip(P, w))
            chk("omega", (M ** 2).sum(), om, om)
    print("all identities hold; worst relative error %.1e" % worst)


if __name__ == "__main__":
    main()
