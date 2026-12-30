# Curated by Paata Ivanisvili
"""Sanity check of Section 7 of the paper for n = m = p = 2 (so r = 4), for large k.  Evidence only, not used in a proof.

Part 1: the positive majorant P_0 + P_1 + P_2 of the scales rho > c|x|, for the weights of the cases (a) and (b).
        Proposition 7.1 says that its norm L^4(w) x L^4(w) -> L^2(w) is at most C k^2.
Part 2: the leading part K(x,x) (int_{|y|<|x|} f_1)(int_{|y|<|x|} f_2) of R_1^{(1)} in the case (a).

All sums are taken over 4k dyadic annuli.  The norms are estimated from below by alternating maximization; the
operators are positive, and the iteration starts with positive functions.  Usage: python3 majorant.py"""
import numpy as np


def angular(k, q, nb=240):
    """Quadrature in the angle phi in (0, pi], both signs counted: weights, phi, theta, Theta_q."""
    edges = np.concatenate([[0.0], np.geomspace(0.05 / k, np.pi, nb)])
    phi = (edges[1:] + edges[:-1]) / 2
    theta = np.sin(phi / 2)
    tau = np.maximum(theta, 1.0 / k)
    return 2 * np.diff(edges), phi, theta, tau ** (-1.0 - q) * ((k * tau) ** (-0.5) + tau ** 0.5)


def toeplitz(size, rate):
    """T[j, i] = 2^{-(i-j) rate} for i >= j and 0 otherwise."""
    e = np.arange(size)[None, :] - np.arange(size)[:, None]
    return np.where(e >= 0, 2.0 ** (-np.maximum(e, 0) * rate), 0.0)


def maximize(norm, adjoint, shape):
    unit = lambda F: F / np.sum(F ** 4) ** 0.25
    F, G, old = unit(np.ones(shape)), unit(np.ones(shape)), 0.0
    for _ in range(400):
        F = unit(adjoint(F, G) ** (1 / 3))
        G = unit(adjoint(G, F) ** (1 / 3))
        value = norm(F, G)
        if abs(value - old) < 1e-7 * value:
            break
        old = value
    return value


def majorant_a(k, ann):
    d, _, th, Th = angular(k, 2.0)
    S = k * (2 ** (1 / k) - 1) * np.sum(d * Th ** (-1 / 3))
    b = 8 - 3 / k
    w = (2 ** b - 1) / b * d * Th
    a0, a1, a2 = np.sum(th ** 2 * w), np.sum(th * w), np.sum(w)
    M, M1 = S ** 0.75 * toeplitz(ann, 3 / (4 * k)), S ** 0.75 * toeplitz(ann, 1 + 3 / (4 * k))
    X, Y = toeplitz(ann, 1 + b / 2).T, toeplitz(ann, b / 2).T

    def out(F, G):
        return X @ ((M @ F) * (M @ G)), Y @ ((M1 @ F) * (M @ G) + (M @ F) * (M1 @ G))

    def norm(F, G):
        x, y = out(F, G)
        return np.sqrt(np.sum(a0 * x * x + 2 * a1 * x * y + a2 * y * y))

    def adjoint(F, G):
        x, y = out(F, G)
        gx, gy = X.T @ (a0 * x + a1 * y), Y.T @ (a1 * x + a2 * y)
        return M.T @ (gx * (M @ G) + gy * (M1 @ G)) + M1.T @ (gy * (M @ G))

    return maximize(norm, adjoint, (ann,))


def majorant_b(k, ann):
    d, _, th, Th = angular(k, 4 / 3)
    W = k * (2 ** (1 / k) - 1) * np.sum(d * Th ** (-3.0))
    b = 8 / 3 - 1 / (3 * k)
    s = ((2 ** b - 1) / b * d * Th) ** 0.75
    M = toeplitz(ann, 2 - 1 / (4 * k))
    X, Y = toeplitz(ann, 1 + 1 / (2 * k)).T, toeplitz(ann, 1 / (2 * k)).T
    means = lambda F: (M @ (F @ s), M @ (F @ (s * th)))

    def out(F, G):
        (m, m1), (l, l1) = means(F), means(G)
        return np.sqrt(W) * (X @ (m * l) + Y @ (m1 * l + m * l1))

    def norm(F, G):
        return np.sqrt(np.sum(out(F, G) ** 2))

    def adjoint(F, G):
        o = np.sqrt(W) * out(F, G)
        gx, gy = X.T @ o, Y.T @ o
        l, l1 = means(G)
        return np.outer(M.T @ (gx * l + gy * l1), s) + np.outer(M.T @ (gy * l), s * th)

    return maximize(norm, adjoint, (ann, len(d)))


def leading_a(k, ann):
    d, phi, _, Th = angular(k, 2.0)
    S = k * (2 ** (1 / k) - 1) * np.sum(d * Th ** (-1 / 3))
    # K(x,x)^2 = 2^{-5} sin(phi)^2 |x|^{-8}
    c = 2.0 ** -5 * (1 - 2 ** (-3 / k)) * k / 3 * np.sum(d * np.sin(phi) ** 2 * Th)
    M = toeplitz(ann, 3 / (4 * k))
    M[np.arange(ann), np.arange(ann)] = 0.5
    M *= S ** 0.75
    norm = lambda F, G: np.sqrt(c * np.sum((M @ F) ** 2 * (M @ G) ** 2))
    adjoint = lambda F, G: M.T @ (c * (M @ F) * (M @ G) ** 2)
    return maximize(norm, adjoint, (ann,))


if __name__ == '__main__':
    for name, fun in (('majorant, case (a)', majorant_a), ('majorant, case (b)', majorant_b),
                      ('leading part of R_1^(1), case (a)', leading_a)):
        ks = (4, 8, 16, 32, 64, 128, 256, 512)
        v = [fun(k, 4 * k) / k ** 2 for k in ks]
        print(name, '\n  norm/k^2: ', '  '.join('k=%d: %.2f' % z for z in zip(ks, v)))
        print('  local exponents: ', '  '.join('%.3f' % (2 + np.log2(v[i + 1] / v[i])) for i in range(len(v) - 1)))
