# Curated by Paata Ivanisvili
"""Numerical test of Lemma 5.1 (floating point, not used in any proof).

Random finite 1-separated sets that satisfy condition (1.5) with theta = 0 are divided into R (integers) and S (the rest).
The clusters, the points z_B and the functions Psi_lambda are built from formula (5.2) and from the residues of P_lambda / sin(pi xi).
Printed: size of the clusters, max over lambda and y of |Psihat_lambda(y)| (1 + (y - lambda)^2), the largest error of the
relations Psihat_lambda(mu) = delta_{lambda mu} on Lambda_0, and the value of Psi_lambda at the end points +-1/2 of I.
"""
import numpy as np

rng = np.random.default_rng(7)


def make(K, eta, nblocks):
    L, x = [], 0.0
    for b in range(nblocks):
        n = int(np.ceil(x)) + (0 if rng.random() < .5 else rng.integers(0, 3))
        if L and n - L[-1] < 1:
            n = int(np.ceil(L[-1] + 1))
        for k in range(rng.integers(1, 12)):
            L.append(float(n))
            n += 1 if rng.random() < .8 else rng.integers(1, 4)
        blk, y = [], L[-1] + 1 + rng.choice([1e-6, 1e-3, .3, .5, .999, rng.random()])
        T = rng.integers(1, 30)
        while len(blk) < T:
            if abs(y - round(y)) < 1e-9:
                y += 1e-6
            if len(blk) >= K and y - blk[-K] < K + eta:
                y = blk[-K] + K + eta
            if abs(y - round(y)) < 1e-9:
                y += 1e-6
            blk.append(y)
            y += 1 + rng.choice([0, 0, 0, 1e-6, .01, rng.random() * .5])
        L += blk
        x = L[-1]
    return np.array(L)


def split(L, K, eta):
    nonint = np.abs(L - np.round(L)) > 1e-8
    assert np.diff(L).min() > 1 - 1e-9
    for i in range(len(L) - K):
        if nonint[i:i + K + 1].all():
            assert L[i + K] - L[i] >= K + eta - 1e-7
    S, R = L[nonint], np.round(L[~nonint]).astype(int)
    fl = np.floor(S).astype(int)
    clusters, cur = [], [0]
    for i in range(1, len(S)):
        if fl[i] == fl[i - 1] + 1:
            cur.append(i)
        else:
            clusters.append(cur)
            cur = [i]
    clusters.append(cur)
    m = K * int(np.ceil(1 / eta))
    assert max(map(len, clusters)) <= m
    J = [list(fl[c]) + [fl[c][-1] + 1] for c in clusters]
    z = np.array([fl[c][-1] + 1 - (S[c] - fl[c]).sum() + 1j for c in clusters])
    poles = np.array(sorted(n for j in J for n in j))
    assert len(set(poles)) == len(poles) and not set(poles) & set(R)
    return S, clusters, z, poles


for trial in range(12):
    K = int(rng.integers(1, 4))
    eta = float(rng.choice([1, .5, .34]))
    L = make(K, eta, 6)
    S, clusters, z, poles = split(L, K, eta)
    zz = {i: zb for c, zb in zip(clusters, z) for i in c}
    zeros = np.concatenate([S.astype(complex), z])
    zeros = zeros[np.argsort(zeros.real)]
    ys = np.arange(L[0] - 20, L[-1] + 20, .0837)
    C0 = err = end = 0
    for i, lam in enumerate(S):
        rest = list(zeros)
        rest.pop(int(np.argmin(np.abs(np.array(rest) - lam))))
        rest.pop(int(np.argmin(np.abs(np.array(rest) - zz[i]))))

        def G(x, skip=None):
            den = [b for b in poles if b != skip]
            v = 1.0 + 0j
            for k, b in enumerate(den):
                v *= (x - rest[k]) / (x - b) if k < len(rest) else 1 / (x - b)
            return v
        c = np.array([G(n, skip=n) for n in poles]) / (G(lam) * np.sin(np.pi * lam))
        x = np.pi * (-1.0) ** (poles % 2) * c
        err = max(err, np.abs(np.sinc(L[:, None] - poles[None, :]) @ x - (np.abs(L - lam) < 1e-9)).max())
        end = max(end, abs((x * (-1.0) ** (poles % 2)).sum()) / np.abs(x).sum())
        C0 = max(C0, (np.abs(np.sinc(ys[:, None] - poles[None, :]) @ x) * (1 + (ys - lam) ** 2)).max())
    print(f"K={K} eta={eta}: {len(L)} points, {len(S)} outside Z, {len(clusters)} clusters with at most {max(map(len, clusters))} points; "
          f"C0={C0:.2f}, error on Lambda_0 {err:.0e}, end points {end:.0e}", flush=True)
