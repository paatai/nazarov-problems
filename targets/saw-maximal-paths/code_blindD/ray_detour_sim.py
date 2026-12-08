"""Monte Carlo of the ray-with-detours construction of Section 4 (evidence only).

For q = 0.99 (p = 0.01) and given n: build psi (ray from 0 to the right, detours along Delta(K) around closed
*-clusters met by the ray), loop-erase it, keep the first n steps (pi), and
  * count the 'clean' positions x in [0, n/2] (definition of Section 4.4 with ell replaced by the largest x whose
    edge is reached within n/2 steps),
  * verify on the sample that each clean x gives an admissible bump of pi inside the first half,
  * report k = number of bumps chosen two apart, versus the proof's guaranteed n/100.
"""
import random
import sys
from collections import deque

NN = [(1, 0), (-1, 0), (0, 1), (0, -1)]
STAR = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]


class Field:
    def __init__(self, p, seed):
        self.p = p
        self.rng = random.Random(seed)
        self.closed = {}

    def is_closed(self, z):
        v = self.closed.get(z)
        if v is None:
            v = self.rng.random() < self.p
            self.closed[z] = v
        return v


def star_cluster(F, z):
    K = {z}
    dq = deque([z])
    while dq:
        u = dq.popleft()
        for dx, dy in STAR:
            v = (u[0] + dx, u[1] + dy)
            if v not in K and F.is_closed(v):
                K.add(v)
                dq.append(v)
    return K


def delta_of(K):
    xs = [z[0] for z in K]
    ys = [z[1] for z in K]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 2, min(ys) - 2, max(ys) + 2
    seen = set()
    dq = deque()
    for x in range(x0, x1 + 1):
        for y in (y0, y1):
            if (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    for y in range(y0, y1 + 1):
        for x in (x0, x1):
            if (x, y) not in seen:
                seen.add((x, y)); dq.append((x, y))
    while dq:
        u = dq.popleft()
        for dx, dy in NN:
            v = (u[0] + dx, u[1] + dy)
            if x0 <= v[0] <= x1 and y0 <= v[1] <= y1 and v not in seen and v not in K:
                seen.add(v); dq.append(v)
    D = set()
    for k in K:
        for dx, dy in STAR:
            v = (k[0] + dx, k[1] + dy)
            if v not in K and v in seen:
                D.add(v)
    return D, (min(xs) - 1, max(xs) + 1)


def bfs_path(D, a, b):
    prev = {a: None}
    dq = deque([a])
    while dq:
        u = dq.popleft()
        if u == b:
            break
        for dx, dy in NN:
            v = (u[0] + dx, u[1] + dy)
            if v in D and v not in prev:
                prev[v] = u; dq.append(v)
    if b not in prev:
        return None
    path = []
    u = b
    while u is not None:
        path.append(u); u = prev[u]
    return path[::-1]


def build_psi(F, n):
    if F.is_closed((0, 0)):
        return None, None
    psi = [(0, 0)]
    intervals = []
    x = 0
    while x < n:
        if not F.is_closed((x + 1, 0)):
            x += 1
            psi.append((x, 0))
            continue
        c = x + 1
        K = star_cluster(F, (c, 0))
        g = max(z[0] for z in K if z[1] == 0)
        D, I = delta_of(K)
        e, f = (c - 1, 0), (g + 1, 0)
        if e not in D or f not in D:
            return None, None  # 0 enclosed (finite cluster) - construction not applicable
        path = bfs_path(D, e, f)
        if path is None:
            return None, None
        psi.extend(path[1:])
        intervals.append(I)
        x = g + 1
    return psi, intervals


def loop_erase(psi):
    out = []
    pos = {}
    for z in psi:
        if z in pos:
            k = pos[z]
            for w in out[k + 1:]:
                del pos[w]
            out = out[:k + 1]
        else:
            pos[z] = len(out)
            out.append(z)
    return out


def run(n, seed, p=0.01):
    F = Field(p, seed)
    psi, intervals = build_psi(F, n)
    if psi is None:
        return None
    LE = loop_erase(psi)
    assert len(LE) >= n + 1
    pi = LE[:n + 1]
    idx = {z: i for i, z in enumerate(pi)}
    onpi = set(pi)
    half = n // 2
    bad = set()
    for (a, b) in intervals:
        bad.update(range(a, b + 1))
    clean = []
    x = 0
    while True:
        if (x + 1, 0) not in idx or idx[(x + 1, 0)] > half:
            if (x + 1, 0) in idx or x > n:
                pass
            if x > n:
                break
        if x not in bad and (x + 1) not in bad and not F.is_closed((x, 1)) and not F.is_closed((x + 1, 1)):
            i = idx.get((x, 0))
            if i is not None and i + 1 <= half and idx.get((x + 1, 0)) == i + 1:
                assert (x, 1) not in onpi and (x + 1, 1) not in onpi
                clean.append(x)
            elif i is None or i + 1 > half:
                if i is not None and i + 1 > half:
                    break
                if i is None:
                    raise AssertionError(f"clean x={x} not on pi")
        x += 1
        if x > n:
            break
    chosen = []
    for x in clean:
        if not chosen or x >= chosen[-1] + 2:
            chosen.append(x)
    detour_steps = len(psi) - 1 - (psi[-1][0])
    return len(clean), len(chosen), len(psi) - 1, len(LE) - 1


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    for n in (2000, 20000):
        res = []
        fails = 0
        for seed in range(20):
            r = run(n, seed)
            if r is None:
                fails += 1
            else:
                res.append(r)
        ks = [r[1] for r in res]
        print(f"n={n}: samples={len(res)} (construction not applicable: {fails}); "
              f"bumps k: min={min(ks)} mean={sum(ks)/len(ks):.1f} (k/n min={min(ks)/n:.4f}); "
              f"proof guarantees k >= n/100 = {n//100}; |psi| mean={sum(r[2] for r in res)/len(res):.0f}, "
              f"|LE| mean={sum(r[3] for r in res)/len(res):.0f}")
