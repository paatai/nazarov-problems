# Curated by Paata Ivanisvili
"""Search for concentration at the centre (floating point; exploration only, not used in any proof).
Central version: P on [-1,1], F = [-1,1] minus E, |E| = 2y.  K_F(0,0) = max |P(0)|^2 / int_F |P|^2 over the n-term sums with fixed frequencies.
E is optimised by alternation: E <- the points of [-1,1] where |P| is largest (total length 2y), P <- the extremal function for F.
Printed: r = (log K_F(0,0) - log K_{[-1,1]}(0,0)) / (2n), for several starting sets E (centred interval, random intervals)."""
import numpy as np, sys
rng = np.random.default_rng(3)
def families(n):
    k = np.arange(n); yield 'cluster (polynomial), step 0.02', 0.02 * k
    yield 'progression, step pi', np.pi * k; yield 'progression, step 1.3', 1.3 * k
    for eps in (0.1, 0.3, 1.0, np.pi): yield 'quadratic eps k^2, eps=%.2f' % eps, eps * k ** 2
    yield 'k^2+5k, eps=0.3', 0.3 * (k ** 2 + 5 * k)
    for L in (10, 40, 160): yield 'random in [0,%dn]' % L, np.sort(rng.uniform(0, L * n, n))
    yield 'progression step pi + jitter 0.5', np.pi * k + rng.uniform(-.5, .5, n)
    J = int(np.log2(n)); yield 'Cantor base 3, step 1', np.array([sum(3 ** j for j in range(J) if (m >> j) & 1) for m in range(2 ** J)], float)
    yield 'half cluster (step 0.02), half progression (step pi)', np.concatenate([0.02 * np.arange(n // 2), np.pi * np.arange(1, n - n // 2 + 1)])
    phi = (1 + 5 ** .5) / 2; yield 'Fibonacci model set', np.array([m + (phi - 1) * np.floor(m / phi) for m in range(n)]) * 1.5
    yield 'sparse clusters of size 4, spacing 12', np.concatenate([12.0 * j + 0.3 * np.arange(4) for j in range(n // 4)])
def extremal(G):
    w, V = np.linalg.eigh(G); keep = w > w.max() * 1e-14; a = V.conj().T @ np.ones(G.shape[0]); c = V[:, keep] @ (a[keep] / w[keep]); return (abs(a[keep]) ** 2 / w[keep]).sum(), c, w.min() / w.max()
def run(name, rho, ys, iters=25, starts=3):
    n = len(rho); Lam = rho.max() - rho.min(); rho = rho - rho.mean(); N = int(max(3000, 16 * Lam * 2 / (2 * np.pi))); t = (np.arange(N) + .5) / N * 2 - 1; h = 2 / N; X = np.exp(1j * np.outer(t, rho))
    K0, _, cond = extremal(X.conj().T @ X * h); out = []
    for y in ys:
        best = 0; m = max(1, int(round(2 * y / h)))
        for s in range(starts):
            E = np.zeros(N, bool)
            if s == 0: E[np.argsort(abs(t))[:m]] = True
            else:
                while E.sum() < m: a = rng.integers(0, N); b = min(N, a + max(1, int(rng.exponential(m / 10)))); E[a:b] = True
                E[np.flatnonzero(E)[m:]] = False
            last = 0
            for it in range(iters):
                F = ~E; K, c, _ = extremal(X[F].conj().T @ X[F] * h); val = (np.log(K) - np.log(K0)) / 2 / n; p = abs(X @ c); E = np.zeros(N, bool); E[np.argsort(-p)[:m]] = True
                if val < last + 1e-6: break
                last = val
            best = max(best, last)
        out.append(best)
    print('%-52s n=%3d L=%7.0f cond %.0e  ' % (name, n, Lam, 1 / max(cond, 1e-300)) + '  '.join('y=%.2f: %.4f (%.2f y)' % (y, r, r / y) for y, r in zip(ys, out)), flush=True)
if __name__ == '__main__':
    ys = (0.02, 0.05, 0.1, 0.2)
    for n in [int(a) for a in sys.argv[1:]] or (16, 32):
        for name, rho in families(n): run(name, rho, ys)
