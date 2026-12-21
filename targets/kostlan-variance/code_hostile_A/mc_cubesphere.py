"""Hostile audit A, check (d): independent Monte Carlo for Var N(f_n) on S^2.

Different from code_A/mc_kostlan_s2.py in both parts:
  - sampler: the monomial basis itself, f(u) = sum_{|alpha|=n} (n!/alpha!)^(1/2) xi_alpha u^alpha (exact covariance (u.v)^n);
  - counter: the triangulated cube sphere {v in Z^3 : max|v_i| = K}, each unit square split by one diagonal, projected radially to S^2.
    For the piecewise-linear interpolant on a triangulation of S^2, the number of nodal domains is the number of connected components of
    the graph whose edges join vertices of equal sign, and the number of nodal curves is that number minus 1.
The mesh size in the rescaled metric (sphere of radius sqrt(n)) is at most sqrt(n)/K =: h.
Usage: nice -n 10 python3 mc_cubesphere.py n samples h seed
"""
import math
import sys
import time
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def cube_sphere(K):
    L = 2 * K + 1
    a = np.arange(-K, K + 1)
    I, J = np.meshgrid(a, a, indexing='ij')
    keys, pts_all, edges = [], [], []
    enc = lambda x, y, z: ((x + K) * L + (y + K)) * L + (z + K)
    for ax in range(3):
        for s in (-K, K):
            c = [None, None, None]
            o = [i for i in range(3) if i != ax]
            c[ax] = np.full_like(I, s); c[o[0]] = I; c[o[1]] = J
            code = enc(c[0], c[1], c[2])
            keys.append(code.ravel())
            pts_all.append(np.stack([c[0].ravel(), c[1].ravel(), c[2].ravel()], 1))
            edges.append(np.stack([code[:-1, :].ravel(), code[1:, :].ravel()], 1))
            edges.append(np.stack([code[:, :-1].ravel(), code[:, 1:].ravel()], 1))
            edges.append(np.stack([code[:-1, :-1].ravel(), code[1:, 1:].ravel()], 1))
    keys = np.concatenate(keys); pts_all = np.concatenate(pts_all)
    uk, idx = np.unique(keys, return_index=True)
    pts = pts_all[idx].astype(float)
    E = np.concatenate(edges)
    E = np.stack([np.searchsorted(uk, E[:, 0]), np.searchsorted(uk, E[:, 1])], 1)
    E = np.unique(np.sort(E, axis=1), axis=0)
    u = pts / np.linalg.norm(pts, axis=1, keepdims=True)
    V, Ecount = len(u), len(E)
    F = 2 * 6 * (2 * K) ** 2
    assert V - Ecount + F == 2, (V, Ecount, F)  # Euler characteristic of the triangulated sphere
    return u, E


def multi_indices(n):
    return np.array([(i, j, n - i - j) for i in range(n + 1) for j in range(n + 1 - i)], dtype=float)


def main():
    n, S, h, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    K = int(math.ceil(math.sqrt(n) / h))
    t0 = time.time()
    u, E = cube_sphere(K)
    P = len(u)
    al = multi_indices(n)
    D = len(al)
    logc = 0.5 * (math.lgamma(n + 1) - np.sum([[math.lgamma(k + 1) for k in a] for a in al], axis=1))
    with np.errstate(divide="ignore"):
        logu = np.log(np.abs(u))
    logu[~np.isfinite(logu)] = -1e30
    neg = (u < 0).astype(float)
    rng = np.random.default_rng(seed)
    batch = max(1, min(S, int(4e8 // (P * 8))))
    Ns = []
    chunk = max(1, int(2e7 // D))
    done = 0
    while done < S:
        b = min(batch, S - done)
        Xi = rng.standard_normal((D, b))
        Fv = np.empty((P, b))
        for s0 in range(0, P, chunk):
            s1 = min(P, s0 + chunk)
            expo = logu[s0:s1] @ al.T + logc
            par = np.rint(neg[s0:s1] @ al.T) % 2
            Phi = np.exp(expo) * (1 - 2 * par)
            Fv[s0:s1] = Phi @ Xi
        sg = Fv > 0
        for k in range(b):
            same = sg[E[:, 0], k] == sg[E[:, 1], k]
            e = E[same]
            G = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(P, P))
            ncomp = connected_components(G, directed=False, return_labels=False)
            Ns.append(ncomp - 1)
        done += b
    Ns = np.array(Ns, dtype=float)
    mean, var = Ns.mean(), Ns.var(ddof=1)
    # standard error of the sample variance via the fourth central moment
    m4 = np.mean((Ns - mean) ** 4)
    se_var = math.sqrt(max(m4 - var ** 2 * (S - 3) / (S - 1), 0) / S)
    print(f"n={n} samples={S} h={h} K={K} vertices={P} D={D} seed={seed}: EN={mean:.3f} (se {Ns.std(ddof=1) / math.sqrt(S):.3f}), "
          f"VarN={var:.3f} (se {se_var:.3f}), VarN/n={var / n:.4f} (se {se_var / n:.4f}), EN/(4 pi n)={mean / (4 * math.pi * n):.5f}, "
          f"time={time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
