# Curated by Paata Ivanisvili
# Sanity checks for blind_reconstruction_L.md (evidence only, no part of the proofs), m = 2, torus R^2/2 pi Z^2.
# (1) N - Omega + 1 lies in {0,1,2} = [0, b_1(T^2)] for {f != l} and {f = l} at every level (1.1).
# (2) N(f_T - l)/(2 pi T)^2: mean, and standard deviation times T, for growing T and several levels (L1, L2).
# (3) superadditivity (5.2) and the upper bound 5.1 for a tiling into squares, with zeros counted on the tile sides.
# (4) numbers of local extrema-type peaks in one disc of radius R/T: empirical tail (L3 for one set).
# Components are computed on the periodic triangular lattice, on which level lines are disjoint closed curves.
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

rng = np.random.default_rng(20261221)


def sample(T, n, alpha):
    """flat band alpha*T <= |k| <= T, variance one"""
    k = np.fft.fftfreq(n, 1.0 / n)
    kx, ky = np.meshgrid(k, k, indexing='ij')
    r = np.hypot(kx, ky)
    mask = (r <= T) & (r >= alpha * T)
    w = np.fft.fft2(rng.standard_normal((n, n))) / n      # Hermitian white noise, unit variances
    return np.real(np.fft.ifft2(w * mask)) * n ** 2 / np.sqrt(mask.sum())


def comps(num, a, b):
    g = coo_matrix((np.ones(len(a), dtype=np.int8), (a, b)), shape=(num, num))
    return connected_components(g, directed=False)


def analyse(f, lev):
    n = f.shape[0]
    s = f > lev
    idx = np.arange(n * n).reshape(n, n)
    e, u, d = np.roll(s, -1, 0), np.roll(s, -1, 1), np.roll(np.roll(s, -1, 0), -1, 1)
    ie, iu, idg = np.roll(idx, -1, 0), np.roll(idx, -1, 1), np.roll(np.roll(idx, -1, 0), -1, 1)
    a = np.concatenate([idx[s == e], idx[s == u], idx[s == d]])
    b = np.concatenate([ie[s == e], iu[s == u], idg[s == d]])
    omega, lab = comps(n * n, a, b)
    # triangles A(i,j) = {(i,j),(i+1,j),(i+1,j+1)}, B(i,j) = {(i,j),(i,j+1),(i+1,j+1)}
    A, B = idx, idx + n * n
    crossA = ~((s == e) & (s == d))
    crossB = ~((s == u) & (s == d))
    diag, hor, ver = (s != d), (s != e), (s != u)
    a = np.concatenate([A[diag], A[hor], B[ver]])
    b = np.concatenate([B[diag], np.roll(B, 1, 1)[hor], np.roll(A, 1, 0)[ver]])
    cnt, tl = comps(2 * n * n, a, b)
    used = np.concatenate([crossA.ravel(), crossB.ravel()])
    ids = np.unique(tl[used])
    return omega, len(ids), lab.reshape(n, n), tl, used


def tiles(f, lev, q, tl, used):
    """components inside single tiles, and sign changes on tile sides (tiles of q x q lattice squares)"""
    n = f.shape[0]
    i, j = np.meshgrid(np.arange(n), np.arange(n), indexing='ij')
    tile = (i // q) * (n // q) + j // q
    t2 = np.concatenate([tile.ravel(), tile.ravel()])[used]
    lb = tl[used]
    mn = np.full(tl.max() + 1, 10**9)
    mx = np.full(tl.max() + 1, -1)
    np.minimum.at(mn, lb, t2)
    np.maximum.at(mx, lb, t2)
    ids = np.unique(lb)
    inside = int((mn[ids] == mx[ids]).sum())
    s = f > lev
    side = int((s[::q, :] != np.roll(s, -1, 1)[::q, :]).sum() + (s[:, ::q] != np.roll(s, -1, 0)[:, ::q]).sum())
    return inside, side


def main():
    print('variance check: %.3f' % np.mean([np.mean(sample(16, 128, 0.0) ** 2) for _ in range(50)]))
    levels = [0.0, 0.5, 1.0, 2.0]
    bad = 0
    for alpha in (0.0, 0.5):
        for T, n, reps in ((8, 128, 300), (16, 256, 200), (32, 512, 100)):
            res = {l: [] for l in levels}
            low = {l: [] for l in levels}
            for _ in range(reps):
                f = sample(T, n, alpha)
                for l in levels:
                    om, N, lab, tl, used = analyse(f, l)
                    if not 0 <= N - om + 1 <= 2:
                        bad += 1
                    ins, side = tiles(f, l, n // 4, tl, used)
                    if not (ins <= N <= ins + side):
                        bad += 1
                    res[l].append(N)
            print(f'alpha={alpha} T={T} n={n} reps={reps}: ' + '; '.join(
                f'l={l}: mean {np.mean(res[l])/(2*np.pi*T)**2:.5f}, sd*T {np.std(res[l])/(2*np.pi*T)**2*T:.4f}'
                for l in levels))
    print('violations of (1) or (3):', bad)
    # (4) one disc of radius 6/T, T = 16: number of components of {f != l} whose maximum point of |f-l| lies in the disc
    T, n, l = 16, 256, 0.5
    x = np.minimum(np.arange(n), n - np.arange(n)) * 2 * np.pi / n
    shifts = [(p, q) for p in range(0, n, 64) for q in range(0, n, 64)]
    disc = np.hypot(*np.meshgrid(x, x, indexing='ij')) <= 6 / T
    counts = []
    for _ in range(250):
        f = sample(T, n, 0.0)
        om, N, lab, tl, used = analyse(f, l)
        g = np.abs(f - l).ravel()
        order = np.argsort(g)
        peak = np.zeros(om, dtype=int)
        peak[lab.ravel()[order]] = order          # the last writer is the maximum
        pk = np.zeros(n * n, dtype=int)
        pk[peak] = 1
        pk = pk.reshape(n, n)
        for (p, q) in shifts:
            counts.append(int(pk[np.roll(np.roll(disc, p, 0), q, 1)].sum()))
    counts = np.array(counts)
    print('peaks in a disc of radius 6/T, T=16, l=0.5: mean %.2f;' % counts.mean(),
          'P(kappa>=k):', {k: round(float((counts >= k).mean()), 5) for k in range(1, counts.max() + 1)})


main()
