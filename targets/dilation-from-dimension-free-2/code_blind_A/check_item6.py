# Curated by Paata Ivanisvili
# Evidence only: Theorem 2, items 1 and 6, in dimension one on a grid.  K=(0,1), A = random union of grid cells.
# A^sharp is computed at the grid points with log-affine nu on grid segments only (fewer conditions, so the computed set can only be
# larger); checked: A_delta inside A^sharp, and lambda(A) >= lambda(A^sharp)^delta for log-affine lambda on all grid segments.
# Only slopes s >= 0 are used, and the mirrored set instead of slopes < 0: then all cumulative sums are dominated by their last terms.
import numpy as np
rng = np.random.default_rng(2); n = 48; TOL = 1e-10
slopes = np.concatenate([[0.0], np.geomspace(.1, 600, 30)])
def cells(s): return np.full(n, 1 / n) if s == 0 else np.exp(s * (np.arange(1, n + 1) / n - 1)) * -np.expm1(-s / n) / s
def cum(w): return np.concatenate([[0], np.cumsum(w)])
def sharp_half(A, d):
    ok = np.ones(n + 1, bool); worst = np.full(n + 1, -9.0)
    for s in slopes:
        w = cells(s); F = cum(w); Fb = cum(np.where(A, 0, w))
        for i in range(n + 1):
            left, right = np.arange(0, i), np.arange(i + 1, n + 1)
            for ys, zs in ((left, right), (right, left)):                 # y on one side of x = i/n, z on the other
                if len(ys) == 0: continue
                b = np.abs(Fb[i] - Fb[ys])[:, None]; G = np.abs(F[i] - F[ys])[:, None]
                p = np.concatenate([[0.0], np.abs(F[zs] - F[i])])[None, :]; T = G + p
                worst[i] = max(worst[i], (b / T + (p / T) ** d).max() - 1)
    return worst
def sharp(A, d): return np.maximum(sharp_half(A, d), sharp_half(A[::-1], d)[::-1]) <= TOL
def A_delta(A, d):
    c = np.concatenate([[0], np.cumsum(A)]); k = np.arange(n + 1); e = c - (1 - d) * k                # condition: e[b]-e[a] >= 0 for a <= i <= b, a < b
    return np.array([e[i:].min() - e[:i + 1].max() >= -1e-9 for i in range(n + 1)])
bad1 = bad2 = 0; tight = 9; sizes = []; larger = 0
for trial in range(40):
    d = rng.choice([.3, .5, .7]); A = rng.random(n) < rng.choice([.5, .7, .85]); k = rng.integers(3, n // 2); j = rng.integers(0, n - k); A[j:j + k] = True
    ok, Ad = sharp(A, d), A_delta(A, d); bad1 += int(np.any(Ad & ~ok)); larger += int(ok.sum() > Ad.sum())
    D = ok[:-1] & ok[1:] & A; sizes.append((int(Ad.sum()), int(ok.sum())))      # cells of A with both ends in A^sharp
    for AA, DD in ((A, D), (A[::-1], D[::-1])):
        for s in slopes:
            w = cells(s); F, FA, FD = cum(w), cum(np.where(AA, w, 0)), cum(np.where(DD, w, 0)); i, l = np.triu_indices(n + 1, 1); T = F[l] - F[i]
            r = (FD[l] - FD[i]) / T; q = (FA[l] - FA[i]) / T - r ** d; q = q[r > 1e-9]
            if len(q): tight = min(tight, q.min()); bad2 += int(q.min() < -TOL)
print("trials 40; A_delta not inside A^sharp: %d; violations of lambda(A) >= lambda(A^sharp)^delta: %d; smallest difference: %.2e" % (bad1, bad2, tight))
print("trials with A^sharp larger than A_delta: %d; sizes (A_delta, A^sharp) in grid points:" % larger, sizes)
