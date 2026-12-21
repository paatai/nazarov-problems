"""Evidence for P1/P2 (Kostlan, m = 3, even n): N = N(f_n) on S^3, N_self, N' = N_{RP^3}.

Point cloud: HALF uniform random points on S^3 and their antipodes; symmetric k-nearest-neighbour graph; the clusters
of same-sign neighbours are the nodal domains. For even n, f(-x) = f(x); on S^m (m >= 2) the nodal domains and
components form a tree on which the antipodal map acts without inverting an edge (the two sides of a component have
opposite signs). Hence N = Omega - 1, N_self = Omega_self - 1, N' = (N + N_self) / 2, where Omega counts the domains
and Omega_self the antipodally invariant ones.

Usage: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B kostlan_s3_self.py HALF SAMPLES n1 n2 ...
"""
import itertools
import math
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

M = 3
K = 12
SEED = 20261221


def exponents(n, dim):
    for c in itertools.combinations(range(n + dim - 1), dim - 1):
        prev, a = -1, []
        for ci in c:
            a.append(ci - prev - 1)
            prev = ci
        a.append(n + dim - 2 - prev)
        yield tuple(a)


def kostlan_matrix(x, n):
    """Columns sqrt(n!/alpha!) x^alpha, so that f = A @ xi with xi standard Gaussian is Kostlan's ensemble."""
    alphas = list(exponents(n, x.shape[1]))
    pw = [np.ones_like(x)]
    for _ in range(n):
        pw.append(pw[-1] * x)
    A = np.empty((x.shape[0], len(alphas)), dtype=np.float32)
    for j, al in enumerate(alphas):
        w = math.exp(0.5 * (math.lgamma(n + 1) - sum(math.lgamma(a + 1) for a in al)))
        v = np.full(x.shape[0], w)
        for i, a in enumerate(al):
            if a:
                v = v * pw[a][:, i]
        A[:, j] = v
    return A


def boot_se(fun, data, rng, B=200):
    idx = rng.integers(0, len(data), size=(B, len(data)))
    return float(np.std([fun(data[i]) for i in idx]))


def main():
    half, samples = int(sys.argv[1]), int(sys.argv[2])
    degrees = [int(a) for a in sys.argv[3:]]
    rng = np.random.default_rng(SEED)
    y = rng.standard_normal((half, M + 1))
    y /= np.linalg.norm(y, axis=1, keepdims=True)
    pts = np.vstack([y, -y])
    P = 2 * half
    _, idx = cKDTree(pts).query(pts, k=K + 1)
    rows = np.repeat(np.arange(P), K)
    cols = idx[:, 1:].ravel()
    print(f"# m={M}, {P} points ({half} antipodal pairs), k={K}, samples={samples}, seed={SEED}")
    print("# n | mean N | Var N | mean N' | Var N' | mean N_self | Var N_self | P(N_self>=2) | "
          "Var N/(4 Var N') | Var N'/n^1.5 | Var N_self/n^1.5 | #(Omega_self=0)")
    for n in degrees:
        assert n % 2 == 0
        t0 = time.time()
        A = kostlan_matrix(y, n)
        res = []
        bad = 0
        for _ in range(samples):
            xi = rng.standard_normal(A.shape[1]).astype(np.float32)
            fh = A @ xi
            s = np.concatenate([fh > 0, fh > 0])
            keep = s[rows] == s[cols]
            G = coo_matrix((np.ones(keep.sum(), dtype=np.int8), (rows[keep], cols[keep])), shape=(P, P))
            omega, lab = connected_components(G, directed=False)
            same = lab[:half] == lab[half:]
            omega_self = np.unique(lab[:half][same]).size
            if omega_self == 0:
                bad += 1
            N = omega - 1
            Nself = max(omega_self - 1, 0)
            res.append((N, Nself, (N + Nself) / 2))
        r = np.array(res, dtype=float)
        N, Ns, Np = r[:, 0], r[:, 1], r[:, 2]
        vN, vNp, vNs = N.var(ddof=1), Np.var(ddof=1), Ns.var(ddof=1)
        ratio = vN / (4 * vNp)
        se_ratio = boot_se(lambda d: d[:, 0].var(ddof=1) / (4 * d[:, 2].var(ddof=1)), r, rng)
        se_vNp = boot_se(lambda d: d[:, 2].var(ddof=1), r, rng)
        print(f"{n:2d} | {N.mean():7.2f} | {vN:7.2f} | {Np.mean():7.2f} | {vNp:6.2f}+-{se_vNp:4.2f} | {Ns.mean():5.3f} | "
              f"{vNs:5.3f} | {np.mean(Ns >= 2):5.3f} | {ratio:5.3f}+-{se_ratio:5.3f} | {vNp / n ** 1.5:6.4f} | "
              f"{vNs / n ** 1.5:6.4f} | {bad}   ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
