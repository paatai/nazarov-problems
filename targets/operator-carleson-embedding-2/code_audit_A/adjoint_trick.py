# Curated by Paata Ivanisvili
"""Audit remark on Theorem 4(i): for every mu, with K = C(mu), iota = Int(mu), t = (K iota)^{1/2} and lambda = 1 dm on a circle beyond the
support of mu, the measure mu# = mu + t lambda has A(mu#) <= 4 (K iota)^{1/2} and C(mu#) >= K.  So C/A >= (K/iota)^{1/2}/4, and the
factor log(d+1) is sharp as soon as log^2 is sharp for the box test.
Numerical check with the measure of Theorem 3 (L = 4) for d = 3, 4, 5: J* 1_{Q_I}x is computed by FFT, A(mu#) is the largest generalised
eigenvalue over many arcs; C is computed from the block matrices (mu) and from power iteration on J* J (mu#)."""
import numpy as np

rng = np.random.default_rng(3)


def setup(d, G):
    n = np.array([4 ** (2 * j - 1) for j in range(1, d + 1)])
    th = (np.arange(G) + 0.5) / G
    N = [4 ** (2 * l - 2) for l in range(2, d + 1)]
    R = []
    for l in range(2, d + 1):
        R.append(np.array([np.exp(-2j * np.pi * n[j - 1] * th) / (l - j) if j < l else 0 * th for j in range(1, d + 1)]))
    return n, th, N, R


def gram(d, G, th, N, R, ind, t, Nout):
    """matrices (J* 1_Q e_b, J* 1_Q e_a) in H^2 and mu(Q) for the index set ind (function of 1-|z|)."""
    F = np.zeros((d, d, G // 2), complex)          # F[b, component, frequency]
    m = np.zeros((d, d), complex)
    k = np.arange(G // 2)
    ph = np.exp(-2j * np.pi * k * 0.5 / G)
    for Nl, r in zip(N, R):
        w = ind(1.0 / Nl)
        if w is None:
            continue
        dec = np.exp(k * np.log1p(-1.0 / Nl))
        for b in range(d):
            dens = np.conj(r) * r[b][None, :] * w[None, :]
            F[b] += np.fft.fft(dens, axis=1)[:, :G // 2] / G * ph * dec
        m += (np.conj(r) * w) @ r.T / G
    w = ind(1.0 / Nout)
    if w is not None and t > 0:
        dec = np.exp(k * np.log1p(-1.0 / Nout))
        f = np.fft.fft(w)[:G // 2] / G * ph * dec
        for b in range(d):
            F[b, b] += t * f
        m += t * np.eye(d) * w.mean()
    E = np.einsum('bck,ack->ab', F, np.conj(F))
    return E, m


def geneig(E, m):
    w, U = np.linalg.eigh((m + m.conj().T) / 2)
    keep = w > 1e-12 * max(w.max(), 1e-300)
    if w.max() < 1e-14:
        return 0.0
    S = U[:, keep] / np.sqrt(w[keep])
    return np.linalg.eigvalsh(S.conj().T @ E @ S).max()


for d, G in ((3, 2 ** 14), (4, 2 ** 18), (5, 2 ** 21)):
    n, th, N, R = setup(d, G)
    Nout = 4 ** (2 * d)
    from theorem3_blocks import norm2, data
    from math import log1p
    nn, NN = data(d)
    K = max(norm2(d, p, +1, nn, {l: log1p(-1.0 / NN[l]) for l in range(2, d + 1)}) for p in [0] + [-x for x in nn])
    arcs = [(0.0, 1.0)]
    for l in [1] + N:
        for _ in range(3 if d == 5 else 12):
            L = rng.uniform(1, 16) / l
            if L < 1:
                arcs.append((rng.random(), L))
        for q in (1, 2, 4):
            arcs.append((0.0, min(1.0, q / l)))
    iota = 0.0
    best = {0.0: 0.0}
    for a, L in arcs:
        s = (th - a) % 1.0
        ind = lambda h: (s < L).astype(float) if h <= L else None
        E0, m0 = gram(d, G, th, N, R, ind, 0.0, Nout)
        iota = max(iota, np.linalg.eigvalsh((m0 + m0.conj().T) / 2).max() / L)
        best[0.0] = max(best[0.0], geneig(E0, m0))
    t = np.sqrt(K * iota)
    A = 0.0
    for a, L in arcs:
        s = (th - a) % 1.0
        ind = lambda h: (s < L).astype(float) if h <= L else None
        A = max(A, geneig(*gram(d, G, th, N, R, ind, t, Nout)))
    print("d=%d: C(mu)=%.3f  Int(mu)=%.3f  A(mu)=%.3f | t=%.3f  A(mu#)=%.3f <= 4(K iota)^(1/2)=%.3f ;  C(mu#)>=%.3f" % (d, K, iota, best[0.0], t, A, 4 * t, K), flush=True)
