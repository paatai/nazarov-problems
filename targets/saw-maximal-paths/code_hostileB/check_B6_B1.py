"""Simulation of the deterministic parts of Lemma B6(b) and of the chain in the proof of Theorem B1 (constructor B).

For each sample of site percolation (closed density p) on a box:
  * B6(b): on {0 <-> dB_R} \\ Bad_1, check that no K in calK surrounds 0, run the axis/detour construction, and verify that the
    result is an open nn-path from 0 of length < 17R ending at rho_t, t >= R (detours = nn-paths inside the outer *-boundary).
  * B1 chain: A = sites of Q*; find a in A with an open NE path of 2n steps (failure = Bad_2-type event or box effect, recorded);
    Lemma B5 (t, b, loop erasure P); m = n - |P|; count Open_{m+1}(b) exactly; enumerate up to CAP glued walks P + gamma' and
    verify they are distinct open SAWs with exactly n steps.
"""
import sys
import random
from collections import deque
import numpy as np

NN = [(1, 0), (-1, 0), (0, 1), (0, -1)]
STAR = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]


class Lattice:
    def __init__(self, rng, p, lo, hi):
        self.lo, self.hi = lo, hi
        W = hi - lo + 1
        self.closed = rng.random((W, W)) < p

    def inside(self, z):
        return self.lo <= z[0] <= self.hi and self.lo <= z[1] <= self.hi

    def is_closed(self, z):
        if not self.inside(z):
            raise IndexError(z)
        return bool(self.closed[z[0] - self.lo, z[1] - self.lo])


def connects_to_dB(lat, R):
    if lat.is_closed((0, 0)):
        return False
    seen = {(0, 0)}; dq = deque([(0, 0)])
    while dq:
        x, y = dq.popleft()
        if max(abs(x), abs(y)) >= R:
            return True
        for dx, dy in NN:
            q = (x + dx, y + dy)
            if q not in seen and max(abs(q[0]), abs(q[1])) <= R and not lat.is_closed(q):
                seen.add(q); dq.append(q)
    return False


def star_cluster(lat, z0, cap):
    K = {z0}; dq = deque([z0])
    while dq:
        x, y = dq.popleft()
        for dx, dy in STAR:
            q = (x + dx, y + dy)
            if q in K:
                continue
            if not lat.inside((q[0] + 3, q[1] + 3)) or not lat.inside((q[0] - 3, q[1] - 3)):
                return None  # touches the box: treat as infinite
            if lat.is_closed(q):
                K.add(q); dq.append(q)
                if len(K) > cap:
                    return None
    return K


def outer_region(K):
    xs = [p[0] for p in K]; ys = [p[1] for p in K]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    seen = set(); dq = deque()
    for x in range(x0, x1 + 1):
        for y in (y0, y1):
            if (x, y) not in K and (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    for y in range(y0, y1 + 1):
        for x in (x0, x1):
            if (x, y) not in K and (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    while dq:
        x, y = dq.popleft()
        for dx, dy in NN:
            q = (x + dx, y + dy)
            if x0 <= q[0] <= x1 and y0 <= q[1] <= y1 and q not in K and q not in seen:
                seen.add(q); dq.append(q)
    return lambda q: (not (x0 <= q[0] <= x1 and y0 <= q[1] <= y1)) or (q in seen)


def nn_path_within(S, a, b):
    prev = {a: None}; dq = deque([a])
    while dq:
        v = dq.popleft()
        if v == b:
            break
        for dx, dy in NN:
            q = (v[0] + dx, v[1] + dy)
            if q in S and q not in prev:
                prev[q] = v; dq.append(q)
    if b not in prev:
        return None
    path = [b]
    while prev[path[-1]] is not None:
        path.append(prev[path[-1]])
    return path[::-1]


def B6b(lat, R, stats):
    """returns Q* or None (event not satisfied); asserts the claims of B6(b)."""
    if not connects_to_dB(lat, R):
        stats['no_conn'] += 1
        return None
    rho = lambda t: (t, 0)
    calK = []; tot = 0; idx = {}
    for j in range(R + 1):
        if lat.is_closed(rho(j)) and rho(j) not in idx:
            K = star_cluster(lat, rho(j), cap=4 * R + 10)
            if K is None:
                stats['bad1'] += 1
                return None
            calK.append(K); tot += len(K)
            for z in K:
                idx[z] = len(calK) - 1
    if tot >= 2 * R:
        stats['bad1'] += 1
        return None
    for K in calK:
        inO = outer_region(K)
        assert inO((0, 0)), "a cluster of calK surrounds 0 although Bad_1 fails"
    path = [(0, 0)]; t = 0; used = set(); detour_len = 0
    while t < R:
        if not lat.is_closed(rho(t + 1)):
            path.append(rho(t + 1)); t += 1
            continue
        k = idx[rho(t + 1)]
        assert k not in used, "cluster used twice"
        used.add(k)
        K = calK[k]
        tp = 1 + max(z[0] for z in K if z[1] == 0 and z[0] >= 0)
        inO = outer_region(K)
        D = {(z[0] + dx, z[1] + dy) for z in K for dx, dy in STAR}
        D = {q for q in D if q not in K and inO(q)}
        assert rho(t) in D and rho(tp) in D
        assert all(not lat.is_closed(q) for q in D), "outer *-boundary contains a closed site"
        seg = nn_path_within(D, rho(t), rho(tp))
        assert seg is not None, "outer *-boundary not nn-connected between rho_t and rho_t'"
        assert len(seg) - 1 <= 8 * len(K) - 1
        detour_len += len(seg) - 1
        path.extend(seg[1:]); t = tp
    L = len(path) - 1
    assert all(abs(path[i][0] - path[i + 1][0]) + abs(path[i][1] - path[i + 1][1]) == 1 for i in range(L))
    assert all(not lat.is_closed(z) for z in path)
    assert path[-1][1] == 0 and path[-1][0] >= R
    assert L < 17 * R, (L, R)
    stats['ok_B6'] += 1
    stats['maxratio'] = max(stats['maxratio'], L / R)
    stats['detours'] += len(used)
    return path


def ne_height(lat, cap):
    """h[x,y] = max number of steps of an open NE path from (x,y) inside the box (0 if closed or at the corner)."""
    W = lat.closed.shape[0]
    h = np.zeros((W, W), dtype=np.int32)
    op = ~lat.closed
    # process anti-diagonals from the top-right corner downwards
    for s in range(2 * W - 2, -1, -1):
        i0 = max(0, s - (W - 1)); i1 = min(W - 1, s)
        i = np.arange(i0, i1 + 1); j = s - i
        best = np.full(i.shape, -1, dtype=np.int32)
        m1 = i + 1 < W
        ii = i[m1]; jj = j[m1]
        cand = np.where(op[ii + 1, jj], h[ii + 1, jj], -1)
        best[m1] = np.maximum(best[m1], cand)
        m2 = j + 1 < W
        ii = i[m2]; jj = j[m2]
        cand = np.where(op[ii, jj + 1], h[ii, jj + 1], -1)
        best[m2] = np.maximum(best[m2], cand)
        val = np.minimum(best + 1, cap)
        val = np.where(op[i, j], val, 0)
        h[i, j] = val
    return h


def loop_erase(path):
    out = []; pos = {}
    for z in path:
        if z in pos:
            k = pos[z]
            for w in out[k + 1:]:
                del pos[w]
            out = out[:k + 1]
        else:
            pos[z] = len(out); out.append(z)
    return out


def B1_chain(lat, Qstar, n, stats, h, CAP=300, rng=None):
    f = lambda z: z[0] + z[1]
    lo = lat.lo
    H = lambda z: int(h[z[0] - lo, z[1] - lo])
    a = None
    for z in Qstar:
        if H(z) >= 2 * n:
            a = z; break
    if a is None:
        stats['no_long_NE'] += 1
        return
    gamma = [a]
    while len(gamma) - 1 < 2 * n:
        x, y = gamma[-1]
        need = 2 * n - (len(gamma) - 1) - 1
        for d in ((1, 0), (0, 1)):
            q = (x + d[0], y + d[1])
            if lat.inside(q) and not lat.is_closed(q) and H(q) >= need:
                gamma.append(q); break
        else:
            raise AssertionError("NE path reconstruction failed")
    k = Qstar.index(a)
    Q = Qstar[:k + 1]; ell = len(Q) - 1
    t = max(f(z) for z in Q) - f(a) + 1
    assert 1 <= t <= ell + 1
    b = gamma[t]
    P = loop_erase(Q + gamma[1:t + 1])
    LP = len(P) - 1
    assert P[0] == (0, 0) and P[-1] == b and len(set(P)) == len(P)
    assert all(f(z) <= f(b) for z in P)
    assert all(not lat.is_closed(z) for z in P)
    assert LP <= 2 * ell + 1 and LP < n / 4 + 1
    m = n - LP
    assert 3 * n / 4 - 1 < m <= n
    # exact count of open NE paths with m steps from b
    cnt = {b: 1}
    layer = {b: 1}
    for step in range(m):
        new = {}
        for z, c in layer.items():
            for d in ((1, 0), (0, 1)):
                q = (z[0] + d[0], z[1] + d[1])
                if not lat.is_closed(q):
                    new[q] = new.get(q, 0) + c
        layer = new
    total = sum(layer.values())
    assert total >= 1
    stats['rate'].append((total.bit_length() - 1) / (m + 1))
    # enumerate up to CAP glued walks by random descent weighted by path counts (backward DP restricted to the cone)
    walks = set()
    for _ in range(CAP):
        g = [b]
        for step in range(m):
            x, y = g[-1]
            opts = [(x + 1, y), (x, y + 1)]
            opts = [q for q in opts if not lat.is_closed(q) and H(q) >= m - step - 1]
            if not opts:
                break
            g.append(rng.choice(opts))
        if len(g) - 1 < m:
            continue
        W = P + g[1:]
        assert len(W) - 1 == n
        assert len(set(W)) == len(W), "glued walk not self-avoiding"
        assert all(not lat.is_closed(z) for z in W)
        assert all(abs(W[i][0] - W[i + 1][0]) + abs(W[i][1] - W[i + 1][1]) == 1 for i in range(n))
        walks.add(tuple(W))
    stats['glued_checked'] += len(walks)
    stats['ok_B1'] += 1


def run(p, R, n, samples, seed, chain=True):
    rng = np.random.default_rng(seed); prng = random.Random(seed)
    stats = dict(no_conn=0, bad1=0, ok_B6=0, maxratio=0.0, detours=0, no_long_NE=0, ok_B1=0, glued_checked=0, rate=[])
    lo = -(17 * R + 12)
    hi = (17 * R + 2 * n + 12) if chain else (17 * R + 12)
    for s in range(samples):
        lat = Lattice(rng, p, lo, hi)
        Q = B6b(lat, R, stats)
        if Q is None or not chain:
            continue
        h = ne_height(lat, 2 * n + 5)
        B1_chain(lat, Q, n, stats, h, rng=prng)
    r = stats.pop('rate')
    rs = f"min {min(r):.3f} med {sorted(r)[len(r)//2]:.3f}" if r else "-"
    print(f"p={p} R={R} n={n} samples={samples}: {stats}; log2|Open_(m+1)(b)|/(m+1): {rs}", flush=True)


if __name__ == '__main__':
    # B6(b) stress tests (no chain): larger p and R to force many detours
    for (p, R, S) in [(0.01, 200, 60), (0.05, 200, 60), (0.1, 150, 60), (0.15, 100, 60), (0.2, 60, 100)]:
        run(p, R, 136 * R, S, seed=int(1000 * p) + R, chain=False)
    # full B1 chain with the constants of the proof
    for (p, R, S) in [(0.01, 1, 40), (0.01, 2, 30), (0.01, 3, 12), (0.05, 2, 30), (0.1, 2, 30), (0.1, 3, 10)]:
        run(p, R, 136 * R, S, seed=17 + R + int(100 * p), chain=True)
