# Curated by Paata Ivanisvili
# Audit 1: tests the geometric lemma for forests of cells (replacement Lemma 6.5) and the duality
# (replacement Lemma 6.4) on the square grid.  Cells = unit squares of a k x k box, arrows to one of
# the 8 neighbours or out of the box, no cycles.  Evidence only, never part of a proof.
import math
import random
import sys

random.seed(1)


def order_from(par, N):
    """vertices in an order in which every vertex precedes its parent; None if there is a cycle"""
    deg = [0] * N
    for v in range(N):
        if par[v] >= 0:
            deg[par[v]] += 1
    st = [v for v in range(N) if deg[v] == 0]
    out = []
    while st:
        v = st.pop()
        out.append(v)
        p = par[v]
        if p >= 0:
            deg[p] -= 1
            if deg[p] == 0:
                st.append(p)
    return out if len(out) == N else None


def nbrs(v, k):
    x, y = divmod(v, k)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy:
                a, b = x + dx, y + dy
                yield a * k + b if 0 <= a < k and 0 <= b < k else -1


def lines(k):
    return [v - k if v >= k else -1 for v in range(k * k)]


def diagonal_dyadic(k):
    """recursive construction of Balister et al., proof of Theorem 4 (k a power of 2)"""
    par = [-2] * (k * k)

    def rec(x0, y0, s, cx, cy, target):
        # square with lower corner (x0,y0), side s; its root is the corner (cx,cy); arrow of the root: target
        if s == 1:
            par[x0 * k + y0] = target
            return
        h = s // 2
        rx = x0 if cx == x0 else x0 + h
        ry = y0 if cy == y0 else y0 + h
        # inner corner of the sub-square that contains the root corner
        ix = x0 + h - 1 if rx == x0 else x0 + h
        iy = y0 + h - 1 if ry == y0 else y0 + h
        for a in (x0, x0 + h):
            for b in (y0, y0 + h):
                if (a, b) == (rx, ry):
                    rec(a, b, h, cx, cy, target)
                else:
                    rec(a, b, h, x0 + h - 1 if a == x0 else x0 + h, y0 + h - 1 if b == y0 else y0 + h, ix * k + iy)

    rec(0, 0, k, 0, 0, -1)
    return par


def wilson(k):
    """uniform spanning forest with wired boundary"""
    N = k * k
    par = [-2] * N
    done = [False] * N
    for s in range(N):
        v = s
        while v >= 0 and not done[v]:
            par[v] = random.choice(list(nbrs(v, k)))
            v = par[v]
        v = s
        while v >= 0 and not done[v]:
            done[v] = True
            v = par[v]
    return par


def test(name, par, k, logl=1000.0):
    N = k * k
    o = order_from(par, N)
    if o is None:
        print(name, k, 'CYCLE')
        return False
    n = [1] * N
    for v in o:
        if par[v] >= 0:
            n[par[v]] += n[v]
    S = sum(math.sqrt(x) for x in n)
    # duality: random increments delta, normalised so that the largest path sum is logl
    d = [random.random() ** 3 + 1e-3 for _ in range(N)]
    down = [0.0] * N
    for v in reversed(o):
        down[v] = d[v] + (down[par[v]] if par[v] >= 0 else 0.0)
    m = max(down)
    d = [x * logl / m for x in d]
    lhs = sum(1 / x for x in d)
    rhs = S * S / (N * logl)
    good = lhs >= rhs * (1 - 1e-9)
    print('%-22s k=%4d  sum sqrt(n)/(k^2 log k)=%.3f   duality lhs/rhs=%.2f  %s'
          % (name, k, S / (N * math.log(k)), lhs / rhs, 'ok' if good else 'FAIL'))
    return good


good = True
for k in (16, 64, 256, 512):
    good &= test('lines', lines(k), k)
    good &= test('dyadic (Balister)', diagonal_dyadic(k), k)
    good &= test('uniform forest', wilson(k), k)
print('ALL OK' if good else 'FAILURE')
sys.exit(0 if good else 1)
