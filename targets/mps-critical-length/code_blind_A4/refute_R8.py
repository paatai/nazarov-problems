# Curated by Paata Ivanisvili
"""Attempt to refute R8 numerically: look for a small quotient  q(a) = int_{-1/2}^{1/2}|sum a_j e(l_j t)|dt / sum |a_j|/j.
For fixed unimodular s the problem  min ||f||_1  subject to  Re sum conj(s_j) a_j/j = 1  is convex; it is solved by iteratively
reweighted least squares; then s := a/|a| and repeat (q decreases). Several starts. Evidence only."""
import numpy as np, sys, time
rng = np.random.default_rng(138)
def quotient(lam, starts=(), its=60, outer=5, over=6):
    lam = np.asarray(lam, float); lam = lam - np.round((lam[0] + lam[-1]) / 2); N = len(lam); j = np.arange(1, N + 1)
    M = int(over * (lam[-1] - lam[0] + 4)); t = (np.arange(M) + .5) / M - .5; E = np.exp(2j * np.pi * np.outer(t, lam))
    best = (9, None)
    for s0 in list(starts) + ['one', 'rand', 'alt']:
        if isinstance(s0, str): s = {'one': np.ones(N), 'rand': np.exp(2j * np.pi * rng.random(N)), 'alt': (-1.) ** j}[s0].astype(complex)
        else: s = np.asarray(s0, complex)
        w = np.ones(M); a = None
        for o in range(outer):
            c = s / j
            for it in range(its):
                G = (E.conj().T * w) @ E / M; G[np.diag_indices(N)] += 1e-12 * np.trace(G).real / N
                x = np.linalg.solve(G, c); a = x / (c.conj() @ x)
                f = np.abs(E @ a); eps = 1e-3 * f.mean() * .9 ** it + 1e-7 * f.mean(); w = 1 / np.sqrt(f * f + eps * eps)
            q = f.mean() / (np.abs(a) / j).sum()
            if q < best[0]: best = (q, a.copy())
            s = np.where(np.abs(a) > 1e-14, a / np.maximum(np.abs(a), 1e-300), 1)
    return best
def runs(L, exc, gapl=None):
    """integer runs of the lengths L; between consecutive runs the exceptional offsets exc[i] (distances from the last integer), then the next integer at distance n"""
    out = []; x = 0
    for i, l in enumerate(L):
        out += [x + k for k in range(l)]; x += l - 1
        if i < len(L) - 1:
            e, n = exc[i % len(exc)]; out += [x + d for d in e]; x += n
    return np.array(out, float)
if __name__ == '__main__':
    t0 = time.time(); print('N, set, smallest quotient found')
    for N in (12, 24, 48, 96, 160): print('integers 1..%d: %.4f' % (N, quotient(np.arange(N))[0]), flush=True)
    for d in (.02, .25, .5, .75, .98):
        print('one exception n+1+%.2f between two runs of length L:' % d, ' '.join('L=%d: %.4f' % (L, quotient(runs([L, L], [([1 + d], 3)]))[0]) for L in (6, 12, 24, 48, 80)), flush=True)
    for l in (1, 2, 4, 8):
        for d in (.02, .5, .98):
            print('runs of length %d, one exception +1+%.2f between them:' % (l, d), ' '.join('N=%d: %.4f' % (len(z), quotient(z)[0]) for z in (runs([l] * r, [([1 + d], 3)]) for r in ((12, 24, 48) if l < 4 else (6, 12, 20)))), flush=True)
    for e, n in ((([1.5, 2.6]), 4), (([1.02, 2.04]), 4), (([1.9, 2.95]), 4), (([1.3, 2.4, 3.6]), 5)):
        print('runs of length 2, exceptions', e, ':', ' '.join('N=%d: %.4f' % (len(z), quotient(z)[0]) for z in (runs([2] * r, [(e, n)]) for r in (8, 16, 28))), flush=True)
    for _ in range(6):
        L = rng.integers(1, 7, 14); ex = []
        for i in range(13):
            k = rng.integers(1, 4); g = np.cumsum(1 + rng.exponential(.25, k)); ex.append((list(g + 1e-3), int(np.floor(g[-1] + 1e-3)) + 2))
        z = runs(L, ex); print('random runs and exceptions (up to 3), N=%d: %.4f' % (len(z), quotient(z)[0]), flush=True)
    print('time %.0f s' % (time.time() - t0))
