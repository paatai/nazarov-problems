"""Numerical evidence for the multiplicity lemma ML (constructor_A.md, Section 7).

For a Gaussian spherical harmonic f_n, sampled on a lat-long grid:
  * nodal components = adjacent (positive domain, negative domain) pairs
    (8-connectivity for {f>0}, 4-connectivity for {f<0}, seam and polar identifications);
  * net = Fibonacci points, spacing ~ 1/n;  K0(z) = #components meeting the geodesic disk D(z, 2/n);
  * T(theta) = max over sets S of k = ceil(theta n^2) net points of #components meeting U_{z in S} D(z, 2/n),
    bracketed by greedy max-coverage (lower) and the sum of the k largest K0 (upper).
Evidence only (grid artefacts near nearly-degenerate saddles are possible).
Usage: python3 multiplicity.py n samples seed [res]
"""
import sys
import json
import heapq
import numpy as np
from scipy.special import sph_harm_y
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

THETAS = [1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1]


def final_labels(mask, structure, wrap_diag):
    lab, nl = ndimage.label(mask, structure=structure)
    Nt, Np = mask.shape
    rows, cols = [], []
    a, b = lab[:, 0], lab[:, -1]
    m = (a > 0) & (b > 0)
    rows += list(a[m]); cols += list(b[m])
    if wrap_diag:
        for sh in (1, -1):
            bb = np.roll(b, sh)
            mm = (a > 0) & (bb > 0)
            mm[0 if sh == 1 else -1] = False
            rows += list(a[mm]); cols += list(bb[mm])
    half = Np // 2
    for r in (0, Nt - 1):
        a, b = lab[r, :half], lab[r, half:]
        m = (a > 0) & (b > 0)
        rows += list(a[m]); cols += list(b[m])
    rows = np.array(rows + list(range(1, nl + 1)), dtype=int) - 1
    cols = np.array(cols + list(range(1, nl + 1)), dtype=int) - 1
    g = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(nl, nl))
    ncomp, cc = connected_components(g, directed=False)
    out = np.full(lab.shape, -1, dtype=np.int64)
    pos = lab > 0
    out[pos] = cc[lab[pos] - 1]
    return out, ncomp


def fibonacci(M):
    i = np.arange(M) + 0.5
    z = 1 - 2 * i / M
    r = np.sqrt(1 - z * z)
    phi = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], axis=1)


def greedy_cover(sets, kmax):
    covered = set()
    heap = [(-len(s), i) for i, s in enumerate(sets)]
    heapq.heapify(heap)
    cov = [0]
    while len(cov) <= kmax and heap:
        g, i = heapq.heappop(heap)
        gain = len(sets[i] - covered)
        if heap and gain < -heap[0][0]:
            heapq.heappush(heap, (-gain, i))
            continue
        covered |= sets[i]
        cov.append(len(covered))
    while len(cov) <= kmax:
        cov.append(cov[-1])
    return cov


def one_sample(n, rng, L, COS, SIN, xyz, net, tree_r):
    a = rng.standard_normal(n + 1)
    b = rng.standard_normal(n + 1)
    b[0] = 0.0
    F = L.T @ (a[:, None] * COS + b[:, None] * SIN)
    Nt, Np = F.shape
    P, npos = final_labels(F > 0, np.ones((3, 3), dtype=int), True)
    Q, nneg = final_labels(F < 0, ndimage.generate_binary_structure(2, 1), False)
    lab = np.where(P >= 0, P, npos + Q)
    keys, mids = [], []
    for (l1, l2, x1, x2) in (
        (lab, np.roll(lab, -1, axis=1), xyz, np.roll(xyz, -1, axis=1)),
        (lab[:-1], lab[1:], xyz[:-1], xyz[1:]),
    ):
        p1, p2 = l1 < npos, l2 < npos
        m = p1 != p2
        lp = np.where(p1, l1, l2)[m]
        ln = np.where(p1, l2, l1)[m]
        keys.append(lp * (nneg + 1) + (ln - npos))
        mids.append((x1[m] + x2[m]) / 2)
    keys = np.concatenate(keys)
    mids = np.concatenate(mids)
    mids /= np.linalg.norm(mids, axis=1, keepdims=True)
    _, comp = np.unique(keys, return_inverse=True)
    ncomp = int(comp.max()) + 1
    nbrs = cKDTree(mids).query_ball_point(net, r=tree_r)
    sets = [set(comp[idx].tolist()) for idx in nbrs]
    K0 = np.array([len(s) for s in sets])
    ks = [int(np.ceil(t * n * n)) for t in THETAS]
    cov = greedy_cover(sets, max(ks))
    Ks = np.sort(K0)[::-1]
    top = np.cumsum(Ks)
    res = {
        "ncomp": ncomp, "ndom": npos + nneg, "K0_mean": float(K0.mean()), "K0_max": int(K0.max()),
        "K0_hist": np.bincount(K0).tolist(),
        "greedy": [cov[k] for k in ks], "topk": [int(min(top[k - 1], ncomp)) for k in ks],
    }
    return res


def main():
    n, S, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    rng = np.random.default_rng(seed)
    Nt, Np = res * n, 2 * res * n
    th = (np.arange(Nt) + 0.5) * np.pi / Nt
    ph = 2 * np.pi * np.arange(Np) / Np
    L = np.array([sph_harm_y(n, m, th, 0.0).real for m in range(n + 1)])
    L[1:] *= np.sqrt(2.0)
    mm = np.arange(n + 1)[:, None]
    COS, SIN = np.cos(mm * ph[None, :]), np.sin(mm * ph[None, :])
    T, PH = np.meshgrid(th, ph, indexing="ij")
    xyz = np.stack([np.sin(T) * np.cos(PH), np.sin(T) * np.sin(PH), np.cos(T)], axis=-1)
    net = fibonacci(int(round(4 * np.pi * n * n)))
    tree_r = 2 * np.sin(1.0 / n)
    out = [one_sample(n, rng, L, COS, SIN, xyz, net, tree_r) for _ in range(S)]
    summ = {"n": n, "res": res, "samples": S, "seed": seed, "net_size": len(net), "thetas": THETAS,
            "ncomp_over_n2": [o["ncomp"] / n ** 2 for o in out],
            "tree_defect": [o["ndom"] - 1 - o["ncomp"] for o in out],
            "K0_mean": float(np.mean([o["K0_mean"] for o in out])),
            "K0_max": [o["K0_max"] for o in out],
            "greedy_over_n2": np.mean([o["greedy"] for o in out], axis=0).tolist(),
            "greedy_over_n2_max": np.max([o["greedy"] for o in out], axis=0).tolist(),
            "topk_over_n2": np.mean([o["topk"] for o in out], axis=0).tolist()}
    summ["greedy_over_n2"] = [g / n ** 2 for g in summ["greedy_over_n2"]]
    summ["greedy_over_n2_max"] = [g / n ** 2 for g in summ["greedy_over_n2_max"]]
    summ["topk_over_n2"] = [g / n ** 2 for g in summ["topk_over_n2"]]
    H = np.zeros(max(len(o["K0_hist"]) for o in out))
    for o in out:
        H[:len(o["K0_hist"])] += o["K0_hist"]
    summ["K0_tail"] = (H[::-1].cumsum()[::-1] / H.sum()).tolist()
    with open(f"ml_n{n}_s{S}_seed{seed}.json", "w") as fh:
        json.dump(summ, fh, indent=1)
    print(json.dumps({k: summ[k] for k in ("n", "K0_mean", "K0_max", "greedy_over_n2", "topk_over_n2")}))
    print("ncomp/n^2:", np.round(summ["ncomp_over_n2"], 4), "tree defect:", summ["tree_defect"])


if __name__ == "__main__":
    main()
