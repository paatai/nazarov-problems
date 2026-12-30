# Curated by Paata Ivanisvili
# Leja sequences (tau = 1) on discretized planar sets (evidence only).
# For n <= N: D_n = max_{k<n} log( ||w_n|| / |w_n'(x_k)| ),  rho_n = log ||w_n|| - n log cap (cap estimated from the largest n).
# Shapes: square, L-shape, 5-star polygon, Koch snowflake (level 4), letter T, Cantor dust (middle thirds, level 6),
# nested circles with small gaps.  The grids are finite; points of the grid are used at most once.
import sys
import numpy as np


def polyline(P, m, closed=True):
    P = np.array(P, complex)
    Q = np.roll(P, -1) if closed else P[1:]
    P = P if closed else P[:-1]
    L = np.abs(Q - P)
    out = []
    for a, b, l in zip(P, Q, L):
        k = max(4, int(round(m * l / L.sum())))
        t = (1 - np.cos(np.pi * (np.arange(k) + 0.5) / k)) / 2   # finer near the corners
        out.append(a + (b - a) * t)
    return np.concatenate(out)


def koch(level):
    P = [0, 1, 0.5 - 1j * np.sqrt(3) / 2]
    for _ in range(level):
        N = []
        for a, b in zip(P, P[1:] + P[:1]):
            d = (b - a) / 3
            N += [a, a + d, a + d + d * np.exp(1j * np.pi / 3), a + 2 * d]
        P = N
    return P


def cantor(level):
    c = np.array([0.0])
    for k in range(level):
        c = np.concatenate([c, c + 2 * 3.0 ** (-k - 1)])
    return c


def shapes(m):
    c = cantor(6)
    gap = lambda r, e, s: r * np.exp(1j * (s + np.linspace(e, 2 * np.pi - e, m // 4)))
    star = [(1 if k % 2 == 0 else 0.4) * np.exp(1j * np.pi * k / 5) for k in range(10)]
    return {
        'square': polyline([0, 1, 1 + 1j, 1j], m),
        'L-shape': polyline([0, 1, 1 + 0.5j, 0.5 + 0.5j, 0.5 + 1j, 1j], m),
        'star': polyline(star, m),
        'koch4': polyline(koch(4), m),
        'T': np.concatenate([polyline([-1, 1], m // 2, False), polyline([0, -1.5j], m // 2, False)]),
        'dust': (c[:, None] + 1j * c[None, :]).ravel(),
        'gap-circles': np.concatenate([gap(1, 0.02, 0), gap(0.5, 0.02, 1), gap(0.25, 0.02, 2), gap(0.125, 0.02, 3)]),
    }


def run(G, N, rng):
    V = np.zeros(len(G))
    idx = [int(rng.integers(len(G)))]
    W = np.zeros(N)              # W[k] = sum_{j != k} log|x_k - x_j|
    rec = []
    best = 0.0
    M = []
    for n in range(1, N + 1):
        x = G[idx[-1]]
        d = np.abs(G - x)
        d[idx[-1]] = 1.0
        l = np.log(d)
        W[n - 1] = V[idx[-1]]
        if n > 1:
            W[:n - 1] += l[idx[:-1]]
        V += l
        V[idx[-1]] = -np.inf
        k = int(np.argmax(V))
        M.append(V[k])
        D = V[k] - W[:n].min()
        best = max(best, D)
        if n in (50, 100, 200, 400, 800, 1600, 3200):
            rec.append((n, best))
        idx.append(k)
    return rec, np.array(M)


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1600
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 24000
    rng = np.random.default_rng(1)
    for name, G in shapes(m).items():
        n1 = min(N, len(G) // 4)
        rec, M = run(G, n1, rng)
        print('%-12s grid %6d ' % (name, len(G)) + '  '.join('n=%d: %.2f (%.2f)' % (n, b, b / np.log(n)) for n, b in rec), flush=True)
