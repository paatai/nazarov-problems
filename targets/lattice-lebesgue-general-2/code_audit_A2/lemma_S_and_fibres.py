"""Curated by Paata Ivanisvili
Audit of N223, part 2.  (A) Lemma S: weighted density delta(R triangle S, v) for the quasi-periodic set R = {k : {k.theta} < t} and for a random set of
density t, against all quadrants and matched edges (kappa = 5/6, 1, 6/5, both signs, both sides), L_1 = 2^7, L_2 = 2^8 (smaller than in the lemma).  Expected:
(1-t) Sigma_S + t Sigma_{complement}, that is about 7.1 or more; Lemma S needs only >= 1, Theorem X only (tau)^2.
(B) Lemma 2: the least value of sum 1/min(j, M+1-j) over the columns that remain when b columns are removed, against 2 ln((M+1)/(b+3)).
(C) Expectations in P1, P2: number of columns over a set of sections, by Monte Carlo over z, for the region under a function h on a fat Cantor set E."""
import numpy as np
rng = np.random.default_rng(11)
hb = lambda x: np.sinc(np.asarray(x) / 8) ** 2                                             # np.sinc(y) = sin(pi y)/(pi y)
L1, L2 = 2 ** 7, 2 ** 8; j1 = np.arange(-24 * L1, 24 * L1 + 1); j2 = np.arange(-24 * L2, 24 * L2 + 1)
w1, w2 = (hb(j1 / L1) ** 2 / L1).astype(np.float32), (hb(j2 / L2) ** 2 / L2).astype(np.float32)
print(f'(A) total weight {w1.sum() * w2.sum():.3f} (exact (16/3)^2 = {256/9:.3f})')
best = {}
for name in ('quasi-periodic', 'random'):
    for t in (0.0, .1, .5, .9, 1.0):
        D = {}
        for a in range(0, len(j1), 512):
            J = j1[a:a + 512][:, None]; ph = (J * np.sqrt(2) + j2[None] * np.sqrt(3) + .123) % 1 if name[0] == 'q' else rng.random((J.shape[0], len(j2)))
            R = ph < t; W = w1[a:a + 512][:, None] * w2[None]
            for s1 in (1, -1):
                for s2 in (1, -1): D['q', s1, s2] = D.get(('q', s1, s2), 0) + W[R != ((s1 * J >= 0) & (s2 * j2[None] >= 0))].sum()
            for ka in (5 / 6, 1, 6 / 5):
                for sg in (1, -1):
                    H = j2[None] >= .3 + sg * ka * L2 / L1 * J
                    for side in (0, 1): D['e', ka * sg, side] = D.get(('e', ka * sg, side), 0) + W[R != (H if side else ~H)].sum()
        print(f'    {name:14s} t = {t:.1f}: least delta over quadrants {min(x for k, x in D.items() if k[0] == "q"):6.3f}, over matched edges {min(x for k, x in D.items() if k[0] == "e"):6.3f}', flush=True)
bad = 0; least = 9
for M in range(1, 401):
    c = np.sort(1 / np.minimum(np.arange(1, M + 1), M + 1 - np.arange(1, M + 1)))           # removing the b largest terms is the worst case
    cs = np.concatenate([[0], np.cumsum(c)])
    for b in range(0, M + 1): g = cs[M - b] - 2 * np.log((M + 1) / (b + 3)); least = min(least, g); bad += g < 0
print(f'(B) M <= 400, all b: violations {bad}, least difference {least:.4f}')


def in_E(s, depth=9):                                                                       # fat Cantor set in [0,1]: remove middle parts 4^-k, |E| = 1/2
    lo, hi, ok = np.zeros_like(s), np.ones_like(s), (s >= 0) & (s <= 1)
    for k in range(1, depth + 1): m = (lo + hi) / 2; g = 4.0 ** -k / 2; ok &= abs(s - m) >= g; left = s < m; hi = np.where(left, m - g, hi); lo = np.where(left, lo, m + g)
    return ok


hh = lambda s: 0.02 + 0.98 * abs(np.sin(7 * s)); u = (np.arange(2 ** 20) + .5) / 2 ** 20; E = in_E(u)
for N in (50.5, 200.25, 800.75):
    cnt = []; bads = []
    for _ in range(400):
        z = rng.random(2); k1 = np.arange(0, int(N) + 2); s = (k1 - z[0]) / N; e = in_E(s); n = np.where(e, np.floor(z[1] + N * hh(s)) - np.floor(z[1]), 0); d = .3; cnt.append((e & (hh(s) > d)).sum()); bads.append((e & (hh(s) > d) & (n < d * N / 2)).sum())
    print(f'(C) N = {N}: mean number of columns with h > 0.3: {np.mean(cnt):.2f}, N |G| = {N * (E & (hh(u) > .3)).mean():.2f}; bad ones among them: {np.mean(bads):.3f}')
