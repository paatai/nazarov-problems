# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of Lemma 5 of blind_reconstruction_A5.md: the functions G_mu, one extra complex zero per cluster.
For random sets with long runs in Z and sparse pieces outside Z: sup over mu, xi of (1+|xi-mu|)^2 |G_mu(xi)| must not grow with N."""
import numpy as np

rng = np.random.default_rng(5)


def make(N, K, eta):
    """1-separated set: runs in Z and pieces outside Z in which any K+1 consecutive elements span >= K+eta."""
    A, B = [], []
    x = 0.0
    while len(A) + len(B) < N:
        n = int(np.ceil(x))
        L = int(rng.integers(1, 60))
        A += list(range(n, n + L))
        x = n + L - 1 + 1.0
        M = int(rng.integers(1, 80))
        piece = [x + rng.choice([0.001, 0.02, 0.3, 0.5, 0.97])]
        while len(piece) < M:
            g = 1.0 + (rng.choice([0, 0, 1e-3, 1e-2]) if rng.random() < .8 else 0.2 * rng.random())
            if len(piece) >= K:
                g = max(g, K + eta - (piece[-1] - piece[-K]))
            piece.append(piece[-1] + g)
        piece = [p + (0.0 if abs(p - round(p)) > 1e-6 else 1e-4) for p in piece]
        B += piece
        x = piece[-1] + 1.0
    return np.array(A, float), np.array(B)


def check(A, B):
    lam = np.sort(np.concatenate([A, B]))
    assert np.min(np.diff(lam)) > 1 - 1e-3
    nm = np.floor(B).astype(int)
    clusters, cur = [], [0]
    for i in range(1, len(B)):
        if nm[i] == nm[i - 1] + 1:
            cur.append(i)
        else:
            clusters.append(cur); cur = [i]
    clusters.append(cur)
    W = max(len(c) for c in clusters) + 1
    zeros, poles, zs, idx = [], [], [], np.zeros(len(B), int)
    for s, c in enumerate(clusters):
        phi = nm[c[-1]] + 1
        z = phi - np.sum(B[c] - nm[c]) + 1j
        zs.append(z); idx[c] = s
        zeros += list(B[c]) + [z]; poles += list(nm[c]) + [phi]
    zeros, poles, zs = np.array(zeros, complex), np.array(poles, float), np.array(zs)
    assert len(set(poles)) == len(poles) and not set(poles) & set(A)

    def logS(x):
        """log|S(x)| for real non-lattice x"""
        return np.log(np.abs(np.sin(np.pi * x))) + np.sum(np.log(np.abs(x - zeros)), 0) - np.sum(np.log(np.abs(x - poles)), 0)

    worst = 0.0
    pick = rng.choice(len(B), size=min(25, len(B)), replace=False)
    for i in pick:
        mu, z = B[i], zs[idx[i]]
        oth = np.abs(zeros - mu) > 1e-12
        logSp = np.log(abs(np.sin(np.pi * mu))) + np.sum(np.log(np.abs(mu - zeros[oth]))) - np.sum(np.log(np.abs(mu - poles)))
        off = np.concatenate([rng.uniform(-3, 3, 150), rng.choice([-1, 1], 250) * 10 ** rng.uniform(0, 4, 250)])
        for x in mu + off:
            g = np.log(abs(mu - z)) - logSp + logS(x) - np.log(abs(x - mu)) - np.log(abs(x - z))
            worst = max(worst, g + 2 * np.log(1 + abs(x - mu)))
    return W, np.exp(worst)


for K, eta in ((1, 1.0), (2, .5), (3, .34)):
    for N in (100, 400, 1600, 6400):
        r = [check(*make(N, K, eta)) for _ in range(3)]
        print(f'K={K} eta={eta} N={N}: W<= {max(a for a, _ in r)}, sup (1+|xi-mu|)^2|G_mu| = ' + ' '.join(f'{b:.3g}' for _, b in r), flush=True)
