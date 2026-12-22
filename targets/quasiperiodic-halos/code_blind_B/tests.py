"""Sanity checks for blind_reconstruction_B.md (evidence, not proof).

(A) Lemma 1: ratio ||S|| / sum_k w(k) for random and structured sets in dimension 1, 2, 3 (L^1 norms by FFT, oversampling 4).
(B) Superlevel sets of Hoelder functions in the plane (fractal, cusp, dust of balls), random levels, integer and non-integer N:
    ||S|| / log^2 N and the tree sum / log^2 N for the two orders of the coordinates.
(C) Steps (2) and (3) of the proof of Theorem L+ with explicit constants, n = 2 and n = 3: every node with G_i > u + delta has the asserted
    number of children, and the number of thin nodes is at most N^i nu_i([u-rho, u+delta+rho]).
"""
import numpy as np
from math import log, sqrt
rng = np.random.default_rng(7)


def norm(mask, over=4):
    sh = [int(2 ** np.ceil(np.log2(over * s))) for s in mask.shape]
    f = np.fft.rfftn(mask.astype(float), s=sh, axes=tuple(range(mask.ndim)))
    w = np.full(f.shape[-1], 2.0); w[0] = 1; w[-1] = 1                      # rfft: weights of the last axis
    return float((np.abs(f) * w).sum() / np.prod(sh))


def tree(mask):
    """sum over S of w(k), coordinates in the given order"""
    if mask.ndim == 1:
        r = int(mask.sum()); return float((1.0 / np.arange(2, r + 2)).sum())
    ax = tuple(range(1, mask.ndim)); ch = np.nonzero(mask.any(axis=ax))[0]
    if mask.ndim == 2:
        H = np.concatenate([[0.0], np.cumsum(1.0 / np.arange(2, mask.shape[1] + 2))])
        return float((H[mask[ch].sum(axis=1)] / np.arange(2, len(ch) + 2)).sum())
    return sum(tree(mask[m]) / (j + 2) for j, m in enumerate(ch))


print('(A) ratio ||S|| / tree sum: min over trials')
for n, sh in ((1, (200,)), (2, (60, 60)), (3, (20, 20, 20))):
    lo = 9e9
    for tr in range(60):
        p = rng.choice([0.02, 0.1, 0.5, 0.9, 1.0]); m = rng.random(sh) < p
        if tr % 3 == 0:                                                    # boxes and boxes with dust
            m[:] = False; m[tuple(slice(0, int(rng.integers(1, s + 1))) for s in sh)] = True
            if tr % 2: m |= rng.random(sh) < 0.01
        if m.any(): lo = min(lo, norm(m) / tree(m))
    print(f'   n={n}: {lo:.4f}   (n-th root {lo ** (1 / n):.4f})')


def fractal(a, J=18):
    ph = rng.random((J, 2)); di = rng.integers(0, 2, J)
    tri = lambda s: 2 * np.abs(s - np.floor(s) - 0.5)

    def F(x, y):
        s = np.zeros(np.broadcast(x, y).shape)
        for j in range(J):
            s += 2.0 ** (-a * j) * tri(2.0 ** j * (x + (1 if di[j] else 0) * y) + ph[j, 0]) * tri(2.0 ** j * (y - (0 if di[j] else 1) * x) + ph[j, 1])
        c = np.minimum(1, 6 * np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)))
        return np.maximum(c, 0) * s
    return F


def cusp(a):                                                              # thin at the left end for every level
    return lambda x, y: np.maximum(0, np.minimum(x, 4 * (1 - x)) - np.abs(y - 0.5) ** a)


P = rng.random((4000, 2)) * [0.6, 1.0]; RP = 0.25 * rng.random(4000) ** 6 * 0.2


def dust(x, y):                                                           # max of cones of very different heights, Lipschitz constant 1
    x, y = np.broadcast_arrays(x, y); s = np.maximum(0, 0.2 - np.maximum(np.abs(x - 0.8), np.abs(y - 0.5)))
    for (p, q), r in zip(P, RP):
        if r < 2e-4: continue
        i0, i1 = np.searchsorted(x[:, 0], [p - r, p + r]); j0, j1 = np.searchsorted(y[0], [q - r, q + r])
        if i1 > i0 and j1 > j0:
            b = s[i0:i1, j0:j1]; np.maximum(b, r - np.hypot(x[i0:i1, j0:j1] - p, y[i0:i1, j0:j1] - q), out=b)
    return s


print('(B) superlevel sets in the plane; rows: function, N; min over 6 levels of ||S||/log^2 N, tree sums/log^2 N (two orders)')
for name, F, us in (('fractal a=0.3', fractal(0.3), None), ('fractal a=0.6', fractal(0.6), None), ('fractal a=1', fractal(1.0), None),
                    ('cusp a=0.3', cusp(0.3), None), ('cusp a=1', cusp(1.0), None), ('dust', dust, (0.0005, 0.001, 0.002, 0.004, 0.02, 0.1))):
    row = []
    lev = None
    for N in (16, 37.3, 90.51, 256, 611.7, 1023.9):
        k = np.arange(0, int(N) + 1) / N; X = F(k[:, None], k[None, :])
        if lev is None: lev = us if us else np.sort(rng.random(6)) * 0.9 * F(np.linspace(0, 1, 400)[:, None], np.linspace(0, 1, 400)[None, :]).max()
        v = [(norm(X > u), tree(X > u), tree((X > u).T)) for u in lev if (X > u).any()]
        L2 = log(N) ** 2; row.append(f'N={N}: ' + ' '.join(f'{min(t[i] for t in v) / L2:.3f}' for i in range(3)))
    print('  ', name, '|', ' | '.join(row))


print('(C) steps (2), (3): F = max_j (h_j - |x-p_j|)_+ (a = H = 1; the partial maxima G_i are explicit), random shift y')
for n, N0, J in ((2, 200, 200), (3, 24, 60)):
    viol2 = viol3 = nodes = 0; worst = 0.0; tight = 9e9
    for tr in range(12):
        N = N0 * (1 + rng.random()); y = rng.random(n); p = rng.random((J, n)); h = 0.4 * rng.random(J) ** 5 + 0.01
        u = float(rng.random() * 0.15 + 0.005); rho = sqrt(n) / N; delta = float(2 * rho + rng.random() * 0.1)
        rad = int(np.ceil((h.max() + 1) * N)) + 2; ax = np.arange(-int(np.ceil(h.max() * N)) - 2, rad + 1)

        def G(pts, i):                                                     # exact partial maximum
            out = np.zeros(len(pts))
            for q, hh in zip(p[:, :i], h):
                I = np.nonzero(np.abs(pts[:, 0] - q[0]) < hh)[0]
                if len(I): out[I] = np.maximum(out[I], hh - np.sqrt(((pts[I] - q) ** 2).sum(axis=1)))
            return out
        grids = {}
        for i in range(1, n + 1):
            g = np.stack(np.meshgrid(*[(ax - y[t]) / N for t in range(i)], indexing='ij'), -1).reshape(-1, i)
            grids[i] = G(g, i).reshape((len(ax),) * i)
        S = grids[n] > u; T = {n: S}
        for i in range(n - 1, 0, -1): T[i] = T[i + 1].any(axis=-1)
        for i in range(1, n):
            R = T[i + 1].sum(axis=-1); good = grids[i] > u + delta; nodes += int(T[i].sum())
            assert not (T[i] & ~(grids[i] > u)).any()                      # step (1)
            need = 2 * N * delta / 2 - 1
            if good.any(): viol2 += int((R[good] < need).sum()); tight = min(tight, float(R[good].min() / max(need, 1)))
            thin = int(((grids[i] > u) & (grids[i] <= u + delta)).sum())
            M = 400000; lo, hi = -h.max(), 1 + h.max(); X = lo + (hi - lo) * rng.random((M, i)); g = G(X, i)
            vol = ((g >= u - rho) & (g <= u + delta + rho)).mean() * (hi - lo) ** i
            err = 5 * (hi - lo) ** i / sqrt(M); viol3 += thin > N ** i * (vol + err); worst = max(worst, thin / (N ** i * vol))
    print(f'   n={n}: {nodes} nodes; violations of (2): {viol2} (smallest quotient {tight:.3f}); violations of (3): {viol3} (largest quotient {worst:.3f})')
