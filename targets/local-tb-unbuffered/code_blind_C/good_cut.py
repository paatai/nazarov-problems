# Lemma 4 of Section 11 (good cut), checked on a grid in d = 2: S = [0,1)^2 with n x n cells, f on 2S, b on S.
# Follows the proof literally: interaction beta_B of b and f at every dyadic scale, bad cubes beta_B > beta_0, function psi (distance to S^c
# in which bad cubes are free, step cost 2|z-z'|/D), then the coarea identity int_0^1 cut({psi > t}) dt = sum b f |x-y|^-d |psi(x)-psi(y)|.
# Printed: length of the bad cubes, min of psi on {dist(x, S^c) >= D}, coarea integral, its bound (2/D) sum_{good} side(B) beta_B, best cut over
# 40 levels with the part of S that is removed, and for comparison the cut of the plain function min(1, dist(x, S^c)/D).
import heapq

import numpy as np

n = 32
h = 1.0 / n
d = 2
xs = (np.arange(n) + 0.5) * h
ys = (np.arange(-n // 2, n + n // 2) + 0.5) * h
X = np.array([(a, c) for a in xs for c in xs])
Y = np.array([(a, c) for a in ys for c in ys])
inS = np.all((Y > 0) & (Y < 1), axis=1)
distY = np.where(inS, np.minimum(Y, 1 - Y).min(axis=1), 0.0)
diff = np.abs(X[:, None, :] - Y[None, :, :]).max(axis=2)
ker = np.where(diff > 0, 1.0 / np.maximum(diff, h) ** d, 0.0)
Sidx = np.nonzero(inS)[0]


def run(name, b, f, p, q, D=0.25):
    b = b / (np.sum(b ** q) * h ** d) ** (1 / q)
    f = f / (np.sum(f ** p) * h ** d) ** (1 / p)
    W = b[:, None] * f[None, :] * ker * h ** (2 * d)
    # scale k: r_{k+1} < |x-y| <= r_k, k >= -1; cube B = 3 B_0, B_0 the dyadic cube of side r_k containing x
    k = np.floor(-np.log2(np.maximum(diff, h) * (1 - 1e-9))).astype(int)
    cubes = {}
    for kk in range(-1, int(np.log2(n)) + 1):
        r = 2.0 ** (-kk)
        cell = np.floor(X / r + 1e-12).astype(int)
        w = np.where(k == kk, W, 0).sum(axis=1)
        for c in {tuple(v) for v in cell}:
            cubes[kk, c] = w[(cell == c).all(axis=1)].sum()
    vals = sorted(cubes.items(), key=lambda t: -t[1])
    # beta_0: the smallest threshold (over the occurring values) for which the total side length of the bad cubes is at most D/2
    total, bad = 0.0, []
    for (kk, c), v in vals:
        if total + 3 * 2.0 ** (-kk) > D / 2 or v <= 0:
            break
        total += 3 * 2.0 ** (-kk)
        bad.append((kk, c))
    good = sum(3 * 2.0 ** (-kk) * v for (kk, c), v in cubes.items() if (kk, c) not in set(bad))
    # psi by Dijkstra's algorithm on the points of 2S; every pair of points is an edge
    psi = np.where(inS, np.inf, 0.0)
    boxes = [((np.array(c) - 1) * 2.0 ** (-kk), (np.array(c) + 2) * 2.0 ** (-kk)) for kk, c in bad]
    member = [np.all((Y >= lo) & (Y <= hi), axis=1) for lo, hi in boxes]
    # points outside S have psi = 0; a point x of S reaches S^c directly at cost 2 dist(x, S^c)/D
    psi = np.minimum(psi, 2 * distY / D)
    done = np.zeros(len(Y), bool)
    heap = [(v, i) for i, v in enumerate(psi)]
    heapq.heapify(heap)
    used = [False] * len(member)
    while heap:
        v, i = heapq.heappop(heap)
        if done[i] or v > psi[i]:
            continue
        done[i] = True
        cand = np.minimum(psi, v + 2 * np.abs(Y - Y[i]).max(axis=1) / D)
        for m, mem in enumerate(member):
            if mem[i] and not used[m]:
                used[m] = True
                cand = np.where(mem, np.minimum(cand, v), cand)
        for j in np.nonzero(cand < psi - 1e-15)[0]:
            psi[j] = cand[j]
            heapq.heappush(heap, (psi[j], j))
    psi = np.minimum(psi, 1.0)

    def energy(g):
        return float((W * np.abs(g[Sidx][:, None] - g[None, :])).sum())

    coarea = energy(psi)
    best = min((float((W * ((psi[Sidx] > t)[:, None] != (psi > t)[None, :])).sum()), t) for t in np.linspace(0.0125, 0.9875, 40))
    removed = float(np.mean(~(psi[Sidx] > best[1])))
    plain = np.minimum(1, distY / D)
    core = distY >= D
    print('%-28s bad cubes %3d, length %.3f; min psi on the core %.3f; coarea %.3f <= bound %.3f; best cut %.3f (removed %.2f); plain cut-off %.3f'
          % (name, len(bad), total, psi[core].min(), coarea, 2 / D * good, best[0], removed, energy(plain)))
    assert psi[core].min() >= 1 - 1e-9 and coarea <= 2 / D * good + 1e-9 and removed <= 1 - (1 - 2 * D) ** d + 1e-9


def spikes(places, background=0.05, size=3e3):
    b, f = np.full(len(X), background), np.full(len(Y), background)
    for (a, c) in places:
        b[np.argmin(np.abs(X - [(a + 0.5) * h, (c + 0.5) * h]).max(axis=1))] = size
        f[np.argmin(np.abs(Y - [(a + 1.5) * h, (c + 0.5) * h]).max(axis=1))] = size
    return b, f


rng = np.random.default_rng(5)
one, two = np.ones(len(X)), np.ones(len(Y))
run('constants', one, two, 1.2, 1.2)
run('random heavy tails', rng.pareto(1.3, len(X)) + 0.1, rng.pareto(1.3, len(Y)) + 0.1, 1.2, 1.2)
# two touching spikes in the transition layer, one for b and one for f: the example that defeats a cut-off depending on dist(x, S^c) only
for p in (1.1, 1.5):
    run('touching spikes, p = q = %.1f' % p, *spikes([(3, 16)]), p, p)
# two pairs of spikes, one behind the other on a line from the boundary to the core: two bad cubes are free at the same time
run('two pairs in a row, p = 1.1', *spikes([(2, 16), (7, 16)]), 1.1, 1.1, D=0.45)
run('two pairs apart, p = 1.1', *spikes([(3, 10), (3, 24)]), 1.1, 1.1, D=0.45)
