"""Curated by Paata Ivanisvili

Section 7.3 of the paper (Rahm's conjecture for fractional sparse operators), n = 1, and the
optional sharper statement of AUDIT_paper_1.md, Section 5 (O2).

mode 'paper':  X_k = beta^((1-gamma)k),        psi(t) = (1+|log2 t|)^(1+delta), delta < q-1
mode 'sharp':  X_k = beta^((1-gamma)k)/eta_k,  psi(t) = omega(|log2 t|), eta_k = omega(k)^(-1/q),
               omega(s) = (1+s)^q (the end point: sum of eta_k = harmonic series)
q = min(p,p').  Printed: sup over intervals of t^p psi(w_Q) and t^p' psi(w_Q), t = |Q|^gamma w_Q,
and A w on the support of w.  Evidence only; one process.
"""
import math

import numpy as np


def cells(beta, N, c, spread):
    pts = np.zeros(1)
    for k in range(1, N + 1):
        m = np.arange(c[k - 1])
        pos = (m * beta) // c[k - 1] if spread else m
        pts = (pts[:, None] * beta + pos[None, :]).ravel()
    return pts


def sup_t(beta, gamma, N, pts, PN, expo, psi):
    unit = float(beta) ** (-N)
    left = pts * unit
    m = len(left)
    best = 0.0
    fac = np.concatenate([[1.0], np.geomspace(1.05, 2.0 ** 60, 300)])
    for j in np.unique(np.round(np.geomspace(1, m, 160)).astype(int)):
        length = left[j - 1:] + unit - left[:m - j + 1]
        ls = np.unique(np.concatenate([[length.min()], np.quantile(length, [0.01, 0.1, 0.5, 1.0])]))
        l = (ls[:, None] * fac).ravel()
        w = j / PN / l
        best = max(best, float(((l ** gamma * w) ** expo * psi(w)).max()))
    w = 1 / PN / unit
    l = unit * 2.0 ** (-np.arange(0, 400) / 2)
    return max(best, float(((l ** gamma * w) ** expo * psi(np.array([w]))).max()))


def run(mode, beta, gamma, p, delta, Nmax):
    pp = p / (p - 1)
    q = min(p, pp)
    if mode == 'paper':
        omega = lambda s: (1 + s) ** (1 + delta)
        eta = lambda k: 1.0
    else:
        omega = lambda s: (1 + s) ** q
        eta = lambda k: 1.0 / (1 + k)
    psi = lambda t: omega(np.abs(np.log2(t)))
    for spread in (False, True):
        rows = []
        for N in range(1, Nmax + 1):
            X = [beta ** ((1 - gamma) * k) / eta(k) for k in range(N + 1)]
            P, c = [1], []
            for k in range(1, N + 1):
                c.append(math.ceil(X[k] / P[-1] - 1e-12))
                P.append(P[-1] * c[-1])
            assert all(x <= y * (1 + 1e-12) and y <= 2 * x for x, y in zip(X, P)) and max(c) <= beta / 4
            if P[-1] > 1_400_000:
                break
            pts = cells(beta, N, c, spread)
            L1 = sup_t(beta, gamma, N, pts, P[-1], p, psi)
            L2 = sup_t(beta, gamma, N, pts, P[-1], pp, psi)
            A = sum(beta ** ((1 - gamma) * k) / P[k] for k in range(N + 1))
            norm = N ** (1 + delta) if mode == 'paper' else 1.0
            rows.append((N, round(L1 / norm, 2), round(L2 / norm, 2), round(A, 3)))
        print(mode, 'beta', beta, 'gamma', gamma, 'p', p, 'spread' if spread else 'packed', rows, flush=True)


for p, delta in ((2.0, 0.5), (3.0, 0.3)):
    run('paper', 64, 0.5, p, delta, 6)
for p in (2.0, 3.0, 1.5):
    run('sharp', 256, 0.5, p, None, 4)
    run('sharp', 64, 2 / 3, p, None, 6)
