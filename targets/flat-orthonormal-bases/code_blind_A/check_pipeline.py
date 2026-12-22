"""Theorem 1, the whole construction for moderate N (illustration, not part of the proof).

For a family (a_y) in F^N (F = R or C) unit vectors are removed one after another.  At dimension k:
  tau = max_y |P_E a_y|^2,  T^2 = 2 tau log(c0 B/tau),  v is sampled from the cut-off Gaussian on E;
  among a few samples the one with the smallest potential sum_y |P_E a_y|^{2p} is used.
Printed:  S = sum_j sup_y |<u_j,a_y>|^2   (proved: <= C (1+log B)),
          the decay exponent of max_y |P_E a_y|^2 against k/N,
          sqrt(N) max |<v_i,a_y>| after the absorption matrix of Theorem 2,
          the same number for a Haar random basis and for the basis (u_j) itself.
"""
import sys
import numpy as np
from check_absorption import absorption_matrix


def theta(s):
    r = np.clip(np.abs(s) - 1, 0, 1)
    return (1 - r * r) ** 3


def gauss(rng, shape, cplx):
    if cplx:
        return rng.normal(size=shape) + 1j * rng.normal(size=shape)
    return rng.normal(size=shape)


def random_onb(rng, N, cplx):
    return np.linalg.qr(gauss(rng, (N, N), cplx))[0]


def family(rng, N, name, cplx):
    I = np.eye(N, dtype=complex if cplx else float)
    if name == "onb":
        return I, 1.0
    if name == "onb repeated x4":
        return np.vstack([I] * 4), 4.0
    if name == "4 onbs":
        return np.vstack([I] + [random_onb(rng, N, cplx) for _ in range(3)]), 4.0
    if name == "subspace of l2(8N)":
        Q = np.linalg.qr(gauss(rng, (8 * N, N), cplx))[0]
        return Q, 1.0
    if name == "spiky subspace":
        # N-dimensional subspace of l2(M): N/2 coordinate vectors + a random N/2-dimensional rest
        h = N // 2
        Q = np.linalg.qr(gauss(rng, (8 * N, N - h), cplx))[0]
        b = np.zeros((h + 8 * N, N), dtype=Q.dtype)
        b[:h, :h] = np.eye(h)
        b[h:, h:] = Q
        return b, 1.0
    raise ValueError(name)


def run(rng, N, name, cplx, c0=1.0, cand=6, p=8):
    a, B = family(rng, N, name, cplx)          # rows a_y; <v,a_y> = sum v_i conj(a_y,i)
    A = a.conj()
    Q = np.eye(N, dtype=A.dtype)               # columns: orthonormal basis of E
    AE = A.copy()                              # AE[y,:] = coordinates of <.,a_y> on E
    U = []
    traj = []
    for k in range(N, 0, -1):
        w = (np.abs(AE) ** 2).sum(1)
        tau = w.max()
        traj.append((k, tau))
        T = np.sqrt(2 * tau * max(np.log(c0 * B / tau), 0.5))
        best = None
        tries = 0
        while best is None or tries < cand:
            g = gauss(rng, (k, 64), cplx)
            z = AE @ g / T
            pr = (theta(z.real) * theta(z.imag)).prod(0) if cplx else theta(z).prod(0)
            ok = np.nonzero(rng.random(64) < pr)[0]
            for i in ok[:cand]:
                c = g[:, i] / np.linalg.norm(g[:, i])
                pot = (np.maximum(w - np.abs(AE @ c) ** 2, 0) ** p).sum()
                if best is None or pot < best[0]:
                    best = (pot, c)
                tries += 1
            if tries == 0 and len(ok) == 0:
                T *= 1.02                       # only to keep the experiment short
        c = best[1]
        U.append(Q @ c)
        # Householder reflection sending c to a multiple of e_1
        ph = c[0] / abs(c[0]) if abs(c[0]) > 0 else 1.0
        h = c.copy(); h[0] += ph
        h /= np.linalg.norm(h)
        Q = Q - 2 * np.outer(Q @ h, h.conj()); Q = Q[:, 1:]
        AE = AE - 2 * np.outer(AE @ h, h.conj()); AE = AE[:, 1:]
    U = np.array(U).T
    assert np.abs(U.conj().T @ U - np.eye(N)).max() < 1e-9
    G = np.abs(A @ U)                          # |<u_j,a_y>|
    M = G.max(0)
    S = (M ** 2).sum()
    O, A0 = absorption_matrix(M)
    V = U @ O.T
    final = np.sqrt(N) * np.abs(A @ V).max()
    direct = np.sqrt(N) * M.max()
    rnd = np.sqrt(N) * np.abs(A @ random_onb(rng, N, cplx)).max()
    ks = np.array([k for k, _ in traj if k >= 4], float)
    ts = np.array([t for k, t in traj if k >= 4])
    slope = np.polyfit(np.log(ks / N), np.log(ts), 1)[0]
    print(f"N={N:4d} {'C' if cplx else 'R'} {name:20s} B={B:3.0f}  S={S:6.2f}  decay exponent={slope:5.2f}"
          f"  after absorption={final:5.2f}  (u_j) itself={direct:5.2f}  random basis={rnd:5.2f}", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    Ns = [int(x) for x in sys.argv[1:]] or [32, 64, 128]
    for N in Ns:
        for cplx in (False, True):
            for name in ("onb", "onb repeated x4", "4 onbs", "subspace of l2(8N)", "spiky subspace"):
                run(rng, N, name, cplx)
