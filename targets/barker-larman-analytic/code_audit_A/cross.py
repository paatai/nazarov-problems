# Curated by Paata Ivanisvili
# Hostile audit A, test 5: the cross blocks O in (5.8), (5.9) of constructor_A.md for fixed tau_* and delta -> 0.
# psi is computed from t_sigma(T) = T + (sigma/3) delta tan(beta) (p(T) - varpi/2) (formula (4.8) up to O(delta^2)), chi = C^infty partition of unity.
# Printed: the diagonal entries for k = 1, 2, 3, the l^1 operator norm sup_j sum_k |O_kj| (k, j <= J), and the bound exp(-2 pi m).
import numpy as np


def bump(s):
    r = np.zeros_like(s); i = np.abs(s) < 1; r[i] = np.exp(-1 / (1 - s[i]**2)); return r


def chi(s):
    return bump(s) / (bump(s - 1) + bump(s) + bump(s + 1))


def blocks(N, p, delta, tau, J=12, n=4001):
    b = np.pi * p / N; tb = np.tan(b); per = 2 * np.pi / N
    P = lambda T: 4 / N * np.arctan(np.exp(-2 * T))
    dP = lambda T: -4 / N / np.cosh(2 * T)
    t = lambda T, sg: T + sg / 3 * delta * tb * (P(T) - per / 2)
    dt = lambda T, sg: 1 + sg / 3 * delta * tb * dP(T)
    b0 = 8 * tb / (3 * N); D = b0 * tau / 2; m = b0 * tau / 10; d = min(1 / 16, m / 4)
    h = {1: tau / delta - d, -1: tau / delta - d + D}; s0 = {1: 0.0, -1: 1 / delta}
    s = np.linspace(-1, 1, n)[1:-1]; w = s[1] - s[0]
    out = []
    for sg in (-1, 1):
        ta = -sg; xi = s0[ta] + s - 1j * h[ta]; T = delta * xi
        for _ in range(60):
            T = T - (t(T, ta) - delta * xi) / dt(T, ta)
        shift = (t(T, sg) - t(T, ta)) / delta; dpsi = dt(T, sg) / dt(T, ta)
        O = np.zeros((J, J), complex)
        for k in range(1, J + 1):
            ek = dpsi * np.exp(2 * np.pi * k * (h[sg] - h[ta]) - 2j * np.pi * k * shift)
            for j in range(1, J + 1):
                O[k - 1, j - 1] = np.sum(chi(s) * np.exp(2j * np.pi * (j - k) * (s0[ta] + s)) * ek) * w
        out.append((sg, np.abs(np.diag(O))[:3], np.abs(O).sum(axis=0).max(), np.abs(O - np.diag(np.diag(O))).sum(axis=0).max()))
    return out, np.exp(-2 * np.pi * m)


for N, p, tau in ((4, 1, .05), (4, 1, .1), (6, 1, .1), (8, 3, .05), (8, 3, .1), (12, 5, .1)):
    for delta in (.1, .05, .025, .0125, .00625):
        r, bound = blocks(N, p, delta, tau)
        print('(%d,%d) tau_*=%.2f delta=%.5f ' % (N, p, tau, delta) + ' | '.join('block (%s,%s): diag %.3f %.3f %.3f, l1 norm %.3f, off-diagonal part %.3f' % ('+' if sg > 0 else '-', '-' if sg > 0 else '+', *dg, nn, od) for sg, dg, nn, od in r) + ' | exp(-2 pi m) = %.3f' % bound)
    print()
