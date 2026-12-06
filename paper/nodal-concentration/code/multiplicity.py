"""Local multiplicity of the nodal set of Gaussian spherical harmonics.

Numerical evidence (Section 10 of main.tex) for the multiplicity bound of
Section 7; nothing here is used in a proof.

Normalisation: f = sum_k xi_k Y_k with xi_k iid N(0, 1/(2n+1)) and sigma(S^2) = 1,
so that E f(x)^2 = 1.  The function is sampled on the latitude-longitude grid with
res*n rows (cell centres in colatitude) and 2*res*n columns.

Nodal domains: components of {f > 0} (8-connectivity) and of {f < 0}
(4-connectivity), with the longitude seam and the two polar rows identified.
Nodal components: adjacent pairs (positive domain, negative domain).  For a
nonsingular f the adjacency graph of the nodal domains is a tree, so
"#domains - 1 - #components" (the tree defect) must vanish; it is reported as a
consistency check of the discretisation.

Net: round(4 pi n^2) Fibonacci points (spacing about 1/n).
K0(z):    number of nodal components meeting the geodesic disk D(z, 2/n)
          (grid edges with a sign change whose midpoints lie in the disk).
T(theta): maximum over sets S of ceil(theta n^2) net points of the number of
          components meeting the union of the disks D(z, 2/n), z in S; it is
          bracketed by greedy max-coverage (lower) and by the sum of the largest
          values of K0 (upper).
s_A(z):   max |f| on the annulus 2/n <= d(x, z) <= 3/n (cubic-spline
          interpolation of the grid at 5 radii x 64 angles).
S36(z):   max |f| over the grid local maxima of |f| in D(z, 36/n).

Usage:  python3 multiplicity.py n samples seed [res]
"""
import sys
import heapq
import numpy as np
from scipy.special import sph_harm_y
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

THETAS = [1e-3, 3e-3, 1e-2, 3e-2, 1e-1]
SA_LEVELS = [0.2, 0.3, 0.4, 0.5, 0.6]
PAD = 4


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


def padded_spline(f):
    """Pad the grid across the poles (phi -> phi + pi) and periodically in phi."""
    Nt, Np = f.shape
    top = np.roll(f[:PAD][::-1], Np // 2, axis=1)
    bot = np.roll(f[-PAD:][::-1], Np // 2, axis=1)
    g = np.vstack([top, f, bot])
    g = np.hstack([g[:, -PAD:], g, g[:, :PAD]])
    return ndimage.spline_filter(g, order=3)


def annulus_max(coef, n, Nt, Np, net, chunk=4000):
    radii = (2.0 + 0.25 * np.arange(5)) / n
    psi = 2 * np.pi * np.arange(64) / 64
    cr, sr = np.cos(radii), np.sin(radii)
    out = np.empty(len(net))
    for s in range(0, len(net), chunk):
        z = net[s:s + chunk]
        t = np.where(np.abs(z[:, 2:3]) < 0.9, [[0.0, 0.0, 1.0]], [[1.0, 0.0, 0.0]])
        e1 = np.cross(z, t)
        e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
        e2 = np.cross(z, e1)
        dirs = (np.cos(psi)[None, :, None] * e1[:, None, :]
                + np.sin(psi)[None, :, None] * e2[:, None, :])
        x = (cr[None, :, None, None] * z[:, None, None, :]
             + sr[None, :, None, None] * dirs[:, None, :, :])
        th = np.arccos(np.clip(x[..., 2], -1, 1))
        ph = np.mod(np.arctan2(x[..., 1], x[..., 0]), 2 * np.pi)
        i = th * Nt / np.pi - 0.5 + PAD
        j = ph * Np / (2 * np.pi) + PAD
        v = ndimage.map_coordinates(coef, [i.ravel(), j.ravel()], order=3,
                                    prefilter=False, mode="nearest")
        out[s:s + chunk] = np.abs(v).reshape(len(z), -1).max(axis=1)
    return out


def disk_max_over_local_maxima(absf, xyz, net_tree, M, n):
    filt = ndimage.maximum_filter(absf, size=3, mode=("nearest", "wrap"))
    loc = (absf >= filt) & (absf > 0)
    pts, vals = xyz[loc], absf[loc]
    out = np.zeros(M)
    nb = net_tree.query_ball_point(pts, r=2 * np.sin(18.0 / n))
    idx = np.concatenate([np.asarray(b, dtype=np.int64) for b in nb])
    val = np.repeat(vals, [len(b) for b in nb])
    np.maximum.at(out, idx, val)
    return out


def one_sample(n, rng, L, COS, SIN, xyz, net, net_tree, scale):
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
    nbrs = cKDTree(mids).query_ball_point(net, r=2 * np.sin(1.0 / n))
    sets = [set(comp[idx].tolist()) for idx in nbrs]
    K0 = np.array([len(s) for s in sets])
    ks = [int(np.ceil(t * n * n)) for t in THETAS]
    cov = greedy_cover(sets, max(ks))
    top = np.cumsum(np.sort(K0)[::-1])
    f = scale * F
    sA = annulus_max(padded_spline(f), n, Nt, Np, net)
    S36 = disk_max_over_local_maxima(np.abs(f), xyz, net_tree, len(net), n)
    return {"ncomp": ncomp, "ndom": npos + nneg, "K0": K0,
            "greedy": [cov[k] for k in ks],
            "topk": [int(min(top[k - 1], ncomp)) for k in ks],
            "sA": sA, "logratio": np.log(np.maximum(S36, sA) / sA)}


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
    net_tree = cKDTree(net)
    scale = np.sqrt(4 * np.pi / (2 * n + 1))
    out = [one_sample(n, rng, L, COS, SIN, xyz, net, net_tree, scale) for _ in range(S)]

    print(f"# multiplicity.py  n={n}  samples={S}  seed={seed}  grid={Nt}x{Np}  net={len(net)}")
    print("# per sample: N/n^2, tree defect, max K0, min s_A, max log(S36/s_A)")
    for o in out:
        print(f"{o['ncomp'] / n ** 2:.4f}  {o['ndom'] - 1 - o['ncomp']:d}  {o['K0'].max():d}"
              f"  {o['sA'].min():.4f}  {o['logratio'].max():.3f}")
    K0 = np.concatenate([o["K0"] for o in out])
    sA = np.concatenate([o["sA"] for o in out])
    lr = np.concatenate([o["logratio"] for o in out])
    ratios = np.array([o["ncomp"] / n ** 2 for o in out])
    print(f"mean N/n^2                  {ratios.mean():.4f}  (sd {ratios.std(ddof=1) if S > 1 else 0:.4f})")
    print(f"tree defects                {[o['ndom'] - 1 - o['ncomp'] for o in out]}")
    print(f"disks D(z,2/n) examined     {len(K0)}")
    print(f"mean K0                     {K0.mean():.4f}")
    for k in range(1, K0.max() + 2):
        print(f"P(K0 >= {k})                 {np.mean(K0 >= k):.3e}  ({int(np.sum(K0 >= k))} disks)")
    for t, kk in zip(THETAS, range(len(THETAS))):
        g = np.mean([o["greedy"][kk] for o in out]) / n ** 2
        gm = np.max([o["greedy"][kk] for o in out]) / n ** 2
        tk = np.mean([o["topk"][kk] for o in out]) / n ** 2
        print(f"theta={t:.0e}: T/n^2 in [{g:.4f}, {tk:.4f}] (greedy mean, top-k mean); "
              f"greedy max {gm:.4f}; theta*log(e/theta) = {t * np.log(np.e / t):.4f}")
    for t in SA_LEVELS:
        print(f"P(s_A <= {t:.1f})              {np.mean(sA <= t):.3e}  ({int(np.sum(sA <= t))} disks)")
    print(f"s_A quantiles 1e-4,1e-2,0.5 {np.quantile(sA, 1e-4):.4f} {np.quantile(sA, 1e-2):.4f}"
          f" {np.quantile(sA, 0.5):.4f}")
    print(f"log(S36/s_A): median {np.median(lr):.3f}, 0.9999-quantile {np.quantile(lr, 0.9999):.3f},"
          f" max {lr.max():.3f}")
    sel = K0 >= 3
    if sel.any():
        print(f"log(S36/s_A) on disks with K0 >= 3: min {lr[sel].min():.3f},"
              f" median {np.median(lr[sel]):.3f}, max {lr[sel].max():.3f}")


if __name__ == "__main__":
    main()
