"""Lemma 5 and Theorem 4: H_A of truncations minus the sum of the periods' energies stays bounded;
   ratio of sum F_N(Y_k) and sum Q(Y_k)."""
import numpy as np
from jacobi_lib import *


def F_blocks(A, P, Q):
    """F_N(Y_k) for blocks, rows of P, Q; coefficient side, vectorised over k by loops over few blocks"""
    return np.array([F_period(A, a, b) for a, b in zip(P, Q)])


def edges(p, q):
    N = len(q)
    ev = []
    for s in (1.0, -1.0):
        M = np.diag(np.asarray(q, float))
        if N == 1:
            M = np.array([[q[0] + 2 * s * p[0]]])
        else:
            for i in range(N):
                f = s if i == 0 else 1.0
                M[i, (i - 1) % N] += p[i] * f
                M[(i - 1) % N, i] += p[i] * f
        ev.append(np.linalg.eigvalsh(M))
    return np.sort(np.concatenate(ev))


def Qk(mu, p, q):
    N = len(q)
    e = edges(p, q)
    val = abs(e[-1] - 2) ** (mu[0] + 2) + abs(e[0] + 2) ** (mu[N] + 2)
    for l in range(1, N):
        b, a = e[-2 * l], e[-1 - 2 * l]
        x = 2 * np.cos(np.pi * l / N)
        g = max(b - a, 0)
        d = 0.0 if a <= x <= b else min(abs(x - a), abs(x - b))
        val += g * g * (g + d) ** mu[l]
    return val


rng = np.random.default_rng(8)
for N, mu in ((3, (0, 4, 0, 2)), (3, (2, 4, 2, 2)), (2, (2, 4, 2)), (4, (2, 0, 4, 2, 0))):
    A = weight([(2 * np.cos(np.pi * l / N), m) for l, m in enumerate(mu)])
    A = A / np.max(np.abs(A))
    s = 0.2
    L = 6000 * N
    n = np.arange(1, L + 1)
    # bounded variation modulo N: fixed N-periodic profiles times n^-s and a second profile times n^-2s
    a1, a2, b1, b2 = (rng.normal(size=N) for _ in range(4))
    amp = 0.12
    p = 1 + amp * (a1[n % N] * n ** (-s) + a2[n % N] * n ** (-2 * s))
    q = amp * (b1[n % N] * n ** (-s) + b2[n % N] * n ** (-2 * s))
    ks = np.arange(L // N)
    P, Qm = p.reshape(-1, N), q.reshape(-1, N)
    FF = F_blocks(A, P, Qm)
    QQ = np.array([Qk(mu, a, b) for a, b in zip(P, Qm)])
    k0 = 20
    out = []
    for M in (100, 500, 2000, 6000):
        H = H_two_sided(A, p[k0 * N:M * N], q[k0 * N:M * N])
        out.append(f'M={M}: H={H:.4f} H-sumF={H - FF[k0:M].sum():+.4f} sumF/sumQ={FF[k0:M].sum() / QQ[k0:M].sum():.3f}')
    print(f'N={N} mu={mu}', ' | '.join(out))
    print('    min and max of F_N/Q over blocks k >= 20:', (FF[k0:] / QQ[k0:]).min().round(4), (FF[k0:] / QQ[k0:]).max().round(4))
