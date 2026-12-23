# Curated by Paata Ivanisvili
# Numerical checks for N162, constructor A2 (evidence only; the proofs do not use them).
#  (A) log I_1(x_0,...,x_q) by exact dynamic programming over all switching sequences, for points on a flat convex
#      polygonal arc (total turning <= arctan(1/7)) in adversarial orders; compared with log(D/Delta).
#  (B) Leja sequences on the bent segment [e^{i(pi-eps)},0] U [0,1], eps = arctan(1/7), and on the union of two middle-third
#      Cantor sets on its two sides: Lambda_n and max_k log(||w_n||/|w_n'(x_k)|).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
EPS = np.arctan(1 / 7)

def log_I(x):
    """x = (x_0,...,x_q) complex; min over switching sequences of the AN product, tau = 1 (log)."""
    q = len(x) - 1
    cost = np.full(q + 1, np.inf); cost[q] = 0.0           # cost[r]: reference x_r before step j
    for j in range(q - 1, -1, -1):
        r = np.arange(j + 1, q + 1)
        with np.errstate(divide='ignore'):
            c = cost[r] + np.log(np.abs(x[r] - x[j]))
        cost[r] = c; cost[j] = c.min()                      # switch to x_j for the later steps
    with np.errstate(divide='ignore'):
        return cost[1:].min() - np.log(np.abs(x[0] - x[1:])).sum()

def polyline_arc(k):
    """convex polygonal arc with k corners, total turning EPS: vertices and a parametrisation by arc length"""
    ang = np.sort(rng.uniform(0, EPS, k + 1)); ang = (ang - ang[0]) / (ang[-1] - ang[0]) * EPS if k else np.array([0.0])
    L = 10 ** rng.uniform(-2, 0, k + 1); L /= L.sum()
    V = np.concatenate([[0], np.cumsum(L * np.exp(1j * ang))]); cum = np.concatenate([[0], np.cumsum(L)])
    def z(s):
        i = np.clip(np.searchsorted(cum, s, side='right') - 1, 0, k); return V[i] + (s - cum[i]) * np.exp(1j * ang[i])
    return z

def vdc(m):
    i = np.arange(m); r = np.zeros(m); f = 0.5
    while i.any(): r += f * (i & 1); i >>= 1; f /= 2
    return r

def part_A(trials=400):
    worst = {}
    for tr in range(trials):
        z = polyline_arc(rng.integers(1, 6)); q = int(10 ** rng.uniform(1, 2.8))
        s0 = rng.uniform(0, 1); kind = ('random', 'alternating', 'vdc', 'far-first')[tr % 4]
        if kind == 'random': s = rng.uniform(0, 1, q)
        elif kind == 'vdc': s = vdc(q)
        else:
            d = np.sort(rng.uniform(1e-4, 1, q) ** rng.uniform(1, 4))[::-1]           # distances to the base point
            sg = np.where(np.arange(q) % 2 == 0, 1, -1) if kind == 'alternating' else np.where(rng.random(q) < 0.5, 1, -1)
            s = s0 + sg * d * np.where(sg > 0, 1 - s0, s0)
            if kind == 'far-first': s = s[::-1]                                         # nearest point first
        x = z(np.concatenate([[s0], s])); d0 = np.abs(x[1:] - x[0])
        if d0[:-1].min() <= 0: continue
        r = log_I(x) / np.log(max(d0.max() / d0[:-1].min(), 2))
        if r > worst.get(kind, (-9,))[0]: worst[kind] = (r, q)
    for k, v in worst.items(): print('A  order %-11s max log I_1 / log(D/Delta) = %6.3f (q=%d)' % (k, *v), flush=True)

def leja(grid, n):
    lw = np.zeros(len(grid)); idx = [int(np.argmax(np.abs(grid)))]
    lw += np.log(np.maximum(np.abs(grid - grid[idx[0]]), 1e-300)); hist = []
    for m in range(1, n):
        i = int(np.argmax(lw)); idx.append(i); hist.append(lw[i])
        lw += np.log(np.maximum(np.abs(grid - grid[i]), 1e-300))
    return np.array(idx), lw

def lebesgue(grid, idx, n):
    X = grid[idx[:n]]
    D = np.abs(X[:, None] - X[None, :]); np.fill_diagonal(D, 1.0); ld = np.log(D).sum(axis=1)       # log|w_n'(x_k)|
    lw = np.log(np.maximum(np.abs(grid[:, None] - X[None, :]), 1e-300)).sum(axis=1)
    Lam = np.exp(lw[:, None] - np.log(np.maximum(np.abs(grid[:, None] - X[None, :]), 1e-300)) - ld[None, :])
    Lam[np.abs(grid[:, None] - X[None, :]) == 0] = 1.0
    return Lam.sum(axis=1).max(), (lw.max() - ld).max()

def part_B(n=256):
    u = np.exp(1j * (np.pi - EPS))
    seg = np.linspace(0, 1, 4001)
    C = np.array([0.0, 1.0])
    for _ in range(9): C = np.concatenate([C / 3, (C + 2) / 3])
    C = np.unique(np.round(C, 12))
    for name, g in (('bent segment', np.concatenate([u * seg[::-1], seg[1:]])), ('Cantor sets on both sides', np.concatenate([u * C[::-1], C[1:]]))):
        idx, _ = leja(g, n)
        for m in (32, 64, 128, 256):
            Lam, A = lebesgue(g, idx, m)
            print('B  %-26s n=%4d  Lambda_n = %8.2f  log Lambda_n/log n = %.3f   max_k A_{n,k}/log n = %.3f' % (name, m, Lam, np.log(Lam) / np.log(m), A / np.log(m)), flush=True)

if __name__ == '__main__':
    part_A(); part_B()
