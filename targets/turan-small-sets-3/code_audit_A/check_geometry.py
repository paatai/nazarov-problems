"""Hostile audit A of turan-small-sets-3: the measure and counting steps (evidence only).
Sets are finite unions of intervals; all measures are exact up to rounding."""
import math, random
import numpy as np
rng = np.random.default_rng(20261222)

def merge(L):
    L = sorted((a, b) for a, b in L if b > a); out = []
    for a, b in L:
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def meas(L): return sum(b - a for a, b in L)
def clip(L, a, b): return [(max(x, a), min(y, b)) for x, y in L if min(y, b) > max(x, a)]
def nbhd(L, d): return merge([(a - d, b + d) for a, b in L])
def inside(L, x):
    starts = np.array([a for a, b in L]); ends = np.array([b for a, b in L])
    i = np.searchsorted(starts, x, side='right') - 1
    return (i >= 0) & (x <= ends[np.maximum(i, 0)])

def random_set(kind, lo, hi):
    if kind == 'few': m = int(rng.integers(1, 6))
    else: m = int(rng.integers(10, 200))
    size = (hi - lo) * 10 ** rng.uniform(-5, -1.2) / m
    if kind == 'cantor':
        L = [(lo, hi)]
        for _ in range(int(rng.integers(2, 7))):
            q = rng.uniform(.05, .45); L = [z for a, b in L for z in ((a, a + q * (b - a)), (b - q * (b - a), b))]
        return merge(L)
    c = rng.uniform(lo, hi, m); l = size * rng.exponential(1, m)
    if kind == 'train': c = lo + (hi - lo) * 2.0 ** (-np.arange(m) % 18) * rng.uniform(.9, 1, m)
    return merge(clip([(a, a + b) for a, b in zip(c, l)], lo, hi))

# --- Lemma B: mean number of holes, outer holes -------------------------------------------------
worst_mean = worst_outer = 0; good_min = 1
for trial in range(1500):
    kind = ['few', 'many', 'cantor', 'train'][trial % 4]
    t, w = 0.0, 1.0; X = random_set(kind, -1.3, 1.3); n = int(rng.integers(1, 9)); N = int(16 * n * 2 ** rng.uniform(0, 5)) + 1; eps = 8 * n / N
    xi = meas(clip(X, -1, 1)); s = (np.arange(4000) + rng.uniform()) / 4000 * .25 + .75; k = np.arange(1, N + 1)
    hole = inside(X, np.outer(s, k) / N) | inside(X, -np.outer(s, k) / N)
    mean = hole.sum(1).mean(); worst_mean = max(worst_mean, mean / (2 + 4 * N * xi))
    out = hole[:, N - 8 * n + 2:].any(1).mean(); nb = nbhd(X, 2 * eps * w); A = meas(clip(nb, .75, 1)) + meas(clip(nb, -1, -.75))
    if out > 0: worst_outer = max(worst_outer, out / (4 * A + 1e-3))
    if A <= 1 / 16:
        ok = (~hole[:, N - 8 * n + 2:].any(1)) & (hole.sum(1) <= 4 + 8 * N * xi); good_min = min(good_min, ok.mean())
print(f'Lemma B: mean holes / (2+4N xi) <= {worst_mean:.3f}; P(outer hole) / (4|N(X) cap A|/w) <= {worst_outer:.3f}; share of good s >= {good_min:.3f} (proof: 1/4)')

# --- Theorem C: choice of w ---------------------------------------------------------------------
worst = 0
for trial in range(3000):
    r = 10 ** rng.uniform(-3, math.log10(.25)); s0 = rng.uniform(r, 1 - r); d = r * 10 ** rng.uniform(-4, 0)
    E = random_set(['few', 'many', 'cantor', 'train'][trial % 4], max(0, s0 - 1.2 * r), min(1, s0 + 1.2 * r)); U = nbhd(E, d)
    if meas(U) > r / 32: continue
    best = min(meas(clip(U, s0 + .75 * w, s0 + w)) + meas(clip(U, s0 - w, s0 - .75 * w)) for w in np.linspace(r / 2, r, 400)); worst = max(worst, best / (r / 48))
print(f'Theorem C: min over w of |N(E) cap A_w| / (r/48) <= {worst:.3f}')

# --- Theorem D: dense spots, components, formula (2) --------------------------------------------
wS = wS2 = wc = w2 = 0; lip = 0
for trial in range(1500):
    h = 10 ** rng.uniform(-3.5, -.3); eta = 10 ** rng.uniform(-3, math.log10(1 / 8)); E = random_set(['few', 'many', 'cantor', 'train'][trial % 4], 0, 1); e = meas(E)
    a = np.array([x for x, y in E]); b = np.array([y for x, y in E]); grid = np.linspace(0, 1, 200001); cum = lambda x: np.clip(x[:, None] - a, 0, b - a).sum(1) if len(a) < 40 else np.interp(x, np.ravel(np.column_stack([a, b])), np.ravel(np.column_stack([np.r_[0, np.cumsum(b - a)[:-1]], np.cumsum(b - a)])))
    kap = np.minimum(np.maximum(grid, h / 2), 1 - h / 2); dens = cum(kap + h / 2) - cum(kap - h / 2); step = grid[1]
    S = dens > eta * h; S2 = dens > eta * h / 2
    if not S.any(): continue
    wS = max(wS, (S.mean() - 2 * step) / (2 * e / eta)); wS2 = max(wS2, (S2.mean() - 2 * step) / (4 * e / eta))
    idx = np.flatnonzero(S); br = np.flatnonzero(np.diff(idx) * step > eta * h / 2 + 2 * step); comps = len(br) + 1
    starts = grid[np.r_[idx[0], idx[br + 1]]]; ends = grid[np.r_[idx[br], idx[-1]]]; U = [(x - eta * h / 4, y + eta * h / 4) for x, y in zip(starts, ends)]
    wc = max(wc, comps / (8 * e / (eta ** 2 * h) + 1))
    for d in 10 ** rng.uniform(-4, 0, 3): w2 = max(w2, meas(nbhd(U, d)) / (4 * e / eta + eta * h / 2 + 16 * d * e / (eta ** 2 * h) + 2 * d))
print(f'Theorem D: |S|/(2|E|/eta) <= {wS:.3f}; |S\'|/(4|E|/eta) <= {wS2:.3f}; #comp(U)/(8|E|/(eta^2 h)+1) <= {wc:.3f}; |N_d(U)|/right side of (2) <= {w2:.3f}')
