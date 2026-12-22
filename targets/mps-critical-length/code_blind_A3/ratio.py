"""Upper bounds for the best constants, i.e. small values of  q(a) = int_{|t|<=len/2} |sum a_j e(lambda_j t)| dt / sum |a_j|/j,
found by local search (floating point, evidence only; a found value is an upper bound for the infimum up to quadrature error).
Search: for fixed phases eps_j minimise int|f| subject to Re sum conj(eps_j) a_j/j = 1 by reweighted least squares, then new phases."""
import numpy as np, sys
rng = np.random.default_rng(11)


def search(lam, length=1.0, starts=4, outer=14, inner=12):
    lam = np.asarray(lam, float); N = len(lam); m = max(400, int(12 * length * (lam[-1] - lam[0] + 2))); m = min(m, 6000)
    x, w = np.polynomial.legendre.leggauss(20); c = (np.arange(m // 20) + .5) / (m // 20) - .5
    t = ((c[:, None] + x / (2 * (m // 20))) * length).ravel(); w = np.tile(w / (2 * (m // 20)) * length, m // 20)
    V = np.exp(2j * np.pi * t[:, None] * (lam - lam.mean())); j = np.arange(1, N + 1); best = (9e9, None)
    for s in range(starts):
        a = [np.ones(N), (-1.0) ** j, rng.normal(size=N) + 1j * rng.normal(size=N), np.exp(2j * np.pi * rng.random(N)) / j ** .5][s % 4].astype(complex)
        for _ in range(outer):
            ep = np.where(abs(a) > 1e-9 * abs(a).max(), a / np.maximum(abs(a), 1e-300), np.exp(2j * np.pi * rng.random(N))); b = ep / j
            for _ in range(inner):
                f = abs(V @ a); W = w / np.maximum(f, 1e-4 * f.max()); H = (V.conj().T * W) @ V; H[np.diag_indices(N)] += 1e-9 * H.trace().real / N
                y = np.linalg.solve(H, b); a = y / (b.conj() @ y).real
            q = (w * abs(V @ a)).sum() / (abs(a) / j).sum()
            if q < best[0]: best = (q, a.copy())
    return best


def thin(N, m, R0):
    lam = []; x = 0.0
    while len(lam) < N: lam += [x + i for i in range(m)]; x += R0
    return np.array(lam[:N])


if __name__ == '__main__':
    print('N = 1:', '%.4f' % search([5.5])[0])
    print('clusters (length 1): two points at distance d:', ' '.join('%g: %.4f' % (d, search([0, d])[0]) for d in (1, .5, .1, .02)))
    print('                     three points 0, d, 2d:   ', ' '.join('%g: %.5f' % (d, search([0, d, 2 * d])[0]) for d in (1, .5, .1)))
    for N in (8, 16, 32, 64):
        out = [('integers', search(np.arange(N))), ('gap 1.02', search(1.02 * np.arange(N))), ('gap 1+1/N', search((1 + 1 / N) * np.arange(N))), ('2 of 3', search(thin(N, 2, 3))), ('7 of 8', search(thin(N, 7, 8))),
               ('random in [1,1.1]', search(np.cumsum(1 + .1 * rng.random(N)))), ('random in [1,2]', search(np.cumsum(1 + rng.random(N))))]
        print('N = %2d:' % N, '  '.join('%s %.4f' % (n, v[0]) for n, v in out)); sys.stdout.flush()
    # R7: S with gaps 1.5, K runs of length 6 with incommensurable shifts
    for K in (0, 1, 2, 4):
        lam = [0.0]; x = 0.0
        for i in range(K + 1):
            for _ in range(4): x += 1.5; lam.append(x)
            if i < K:
                x += 1 + .37 * ((i * .618) % 1) + .05
                for r in range(6): lam.append(x); x += 1
                x -= 1
        print('S with %d runs, N = %d: %.4f' % (K, len(lam), search(lam)[0])); sys.stdout.flush()
