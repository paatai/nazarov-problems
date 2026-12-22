# Curated by Paata Ivanisvili
"""Survey of maximizers of cost_mu(K) over measures of mass M (numerical evidence only; no proof uses it).
Global search: periodic, random and continuation starts, local ascent (BFGS in positions and log-masses), insertion of atoms at the maximum of |v|.
If |v| reaches its maximum also at a point outside the support, the search is repeated with more starts (a true maximizer can have this
degeneracy, but in all cases seen here it was a sign that the search had stopped at a worse critical point).
Printed for each case: U = max|v|^2/cost^2, U/(1+sqrt(n/M)), max|v|/Lambda(M,n), log cost - log D(M,n), number of atoms, touching points."""
import numpy as np, sys, warnings
from maxi import search, stats, val, E, solve
warnings.filterwarnings('ignore')
def touch(K, b):
    c, t, m, v = b; L = 512 * max(K); g = np.arange(L) / L; a = np.abs(val(v, g)); V = a.max()
    loc = [g[i] for i in range(L) if a[i] >= a[i - 1] and a[i] > a[(i + 1) % L] and a[i] > V * (1 - 1e-6)]
    return sum(1 for x in loc if np.min(np.abs(((x - t) + .5) % 1 - .5)) > 2 / L), V
def run(K, Ms, rng, r0=12):
    prev = []; out = []
    for M in Ms:
        b, _ = search(K, M, rng, prev, nrand=r0); off, V = touch(K, b); tries = 0
        while off and tries < 3:
            b2, _ = search(K, M, rng, prev + [(b[1], b[2])] + [(b[1] + rng.normal(0, .02, len(b[1])), b[2]) for _ in range(4)], nrand=3 * r0)
            if b2[0] > b[0] * (1 + 1e-9): b = b2
            off, V = touch(K, b); tries += 1
        prev = [(b[1], b[2])]; n = len(K); U, f, W = stats(K, M, b); e = E(M, n)
        out.append((K, M, U, U / (1 + np.sqrt(n / M)), V / e.sum(), .5 * np.log(b[0]) - .5 * np.log((e ** 2).sum()), len(b[1]), off, f))
        print('K=%s M=%g: U=%.4f U/(1+sqrt(n/M))=%.4f V/Lambda=%.5f logcost-logD=%.5f atoms=%d off=%d freq=%.2f' % out[-1], flush=True)
    return out
if __name__ == '__main__':
    rng = np.random.default_rng(2026); res = []
    structured = [[1], [6], [1, 2, 3, 4], [2, 3, 4, 5], [3, 6, 9, 12], [5, 6, 7, 8], [1, 2, 4, 8], [1, 2, 11, 12], [1, 12], [2, 3, 5, 7]]
    rand = []
    while len(rand) < 14:
        n = int(rng.integers(1, 6)); N = int(rng.integers(n, 33)); K = sorted(rng.choice(np.arange(1, N + 1), n, replace=False).tolist())
        if K not in structured + rand: rand.append(K)
    for K in structured + rand: res += run(K, (.5, 1., 2., 4.), rng)
    print('cases %d; max U/(1+sqrt(n/M)) = %.4f; max V/Lambda = %.6f; max(log cost - log D) = %.2e; cases with touching points off the support: %d; max atoms/maxK = %.3f'
          % (len(res), max(r[3] for r in res), max(r[4] for r in res), max(r[5] for r in res), sum(r[7] > 0 for r in res), max(r[6] / max(r[0]) for r in res)))
