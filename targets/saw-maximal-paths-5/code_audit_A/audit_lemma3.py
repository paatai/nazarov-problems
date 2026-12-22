# Curated by Paata Ivanisvili
"""Hostile audit: Lemmas 2 and 3 of constructor_A.md, tested with the gamma, the step and the room of the proof.
Written from the text only.  Every check uses the definitions (graph Z^d, open set {a,b} u gamma, room U, N[U]):
  gamma in N[B]; the open sites form the path a, gamma, b without further edges; N[U] lies at distance <= 2 from B;
  N[U] contains no open site except the two ends of the step; both ends have a neighbour in U; |U| = 20.
Free choices of the proof (iota, kappa, order of the moves, f, c) are made at random."""
import itertools
import random
import sys

rnd = random.Random(5)
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
mul = lambda k, a: tuple(k * x for x in a)


def unit(d, i, s=1):
    return tuple(s if j == i else 0 for j in range(d))


def room(u, v, f, c):
    e = sub(v, u)
    cells = [(a, k) for a in (0, 1) for k in (1, 2)] + [(a, k) for a in range(c, c + 4) for k in range(3, 7)]
    return {add(u, add(mul(a, e), mul(k, f))) for a, k in cells}


class Box:
    def __init__(self, lo, hi):
        self.lo, self.hi, self.d = lo, hi, len(lo)
        self.units = [unit(self.d, i, s) for i in range(self.d) for s in (1, -1)]

    def proj(self, y):
        return tuple(min(max(t, l), h) for t, l, h in zip(y, self.lo, self.hi))

    def dist(self, y):
        return sum(abs(p - q) for p, q in zip(y, self.proj(y)))

    def has(self, y):
        return all(l <= t <= h for t, l, h in zip(y, self.lo, self.hi))

    def S(self, y):
        return {unit(self.d, i, 1 if t > 0 else -1) for i, t in enumerate(sub(y, self.proj(y))) if t}

    def column(self, v, e):
        """c = -2 or 0 such that v+ae is in the box for a = c..c+3"""
        return rnd.choice([c for c in (-2, 0) if self.has(add(v, mul(c, e))) and self.has(add(v, mul(c + 3, e)))])


def lemma2(B, v, w):
    """path from v to w, step (x, x+e) with orientation from x, direction f, c"""
    d = B.d
    eq = [j for j in range(d) if v[j] == w[j]]
    sg = [1 if w[i] > v[i] else -1 for i in range(d)]
    moves = [i for i in range(d) for _ in range(abs(w[i] - v[i]))]
    if eq:
        j = rnd.choice(eq)
        f = rnd.choice([f for f in (unit(d, j), unit(d, j, -1)) if B.has(add(v, mul(6, f)))])
        rnd.shuffle(moves)
        e = unit(d, moves[0], sg[moves[0]])
        c = B.column(v, e)
    else:
        back = [j for j in range(d) if B.has(add(v, mul(-6, unit(d, j, sg[j]))))]
        fwd = [j for j in range(d) if B.has(add(w, mul(6, unit(d, j, sg[j]))))]
        if back:
            j = rnd.choice(back)
            f = unit(d, j, -sg[j])
            rnd.shuffle(moves)
            k = rnd.choice([t for t, i in enumerate(moves) if i != j])
            moves[0], moves[k] = moves[k], moves[0]
            e = unit(d, moves[0], sg[moves[0]])
            c = B.column(v, e)
        elif fwd:
            path, st, f, c, case = lemma2(B, w, v)
            return path[::-1], st, f, c, '2b'
        else:
            mid = [i for i in moves if i > 1]
            rnd.shuffle(mid)
            moves = [0] * abs(w[0] - v[0]) + mid + [1] * abs(w[1] - v[1])
            e, f, c = unit(d, 0, sg[0]), unit(d, 1, sg[1]), 0
    path = [v]
    for i in moves:
        path.append(add(path[-1], unit(d, i, sg[i])))
    return path, (v, add(v, e)), f, c, '1' if eq else ('2a' if back else '2c')


def construct(B, a, b):
    v, w = B.proj(a), B.proj(b)
    Sa, Sb = B.S(a), B.S(b)
    if v != w:
        i, k = rnd.choice(sorted(Sa)), rnd.choice(sorted(Sb))
        g, h = add(v, i), add(w, k)
        if sum(map(abs, sub(g, h))) == 1:
            assert i == k
            return [g, h], (g, h), mul(-1, i), B.column(v, sub(h, g)), 'I.1'
        path, st, f, c, case = lemma2(B, v, w)
        return [g] + path + [h], st, f, c, 'I.2(' + case + ')'
    if Sa - Sb and Sb - Sa:
        i, k = rnd.choice(sorted(Sa - Sb)), rnd.choice(sorted(Sb - Sa))
        return [add(v, i), v, add(v, k)], (add(v, i), v), mul(-1, k), 0, 'II.1'
    y1 = b if len(Sb) == 2 else a
    i, = Sa & Sb
    return [add(v, i)], (add(v, i), y1), mul(-1, i), -2, 'II.2'


def check(B, a, b):
    gamma, (u, v), f, c, case = construct(B, a, b)
    U = room(u, v, f, c)
    nU = U | {add(z, e) for z in U for e in B.units}
    line = [a] + gamma + [b]
    O = set(line)
    ok = len(O) == len(line) and all(B.dist(z) <= 1 for z in gamma) and len(U) == 20 and all(B.dist(z) <= 2 for z in nU)
    for i, z in enumerate(line):
        want = {line[j] for j in (i - 1, i + 1) if 0 <= j < len(line)}
        ok &= {x for x in (add(z, e) for e in B.units) if x in O} == want
    ok &= any({line[i], line[i + 1]} == {u, v} for i in range(len(line) - 1))
    ok &= nU & O == {u, v} and not U & {u, v}
    ok &= any(add(u, e) in U for e in B.units) and any(add(v, e) in U for e in B.units)
    return ok, case


def shell(B, grid):
    """all sites at distance 2 whose projection has its free coordinates in grid"""
    d, out = B.d, []
    for i in range(d):
        for s in (1, -1):
            for v in itertools.product(*[(B.hi[i] if s > 0 else B.lo[i],) if j == i else grid[j] for j in range(d)]):
                out.append(add(v, unit(d, i, 2 * s)))
        for k in range(i):
            for s, t in itertools.product((1, -1), repeat=2):
                side = {i: B.hi[i] if s > 0 else B.lo[i], k: B.hi[k] if t > 0 else B.lo[k]}
                for v in itertools.product(*[(side[j],) if j in side else grid[j] for j in range(d)]):
                    out.append(add(add(v, unit(d, i, s)), unit(d, k, t)))
    return out


def run(name, B, A, L, sample=None):
    count, bad, n = {}, 0, 0
    pairs = ((a, b) for a in A for b in L) if sample is None else ((rnd.choice(A), rnd.choice(L)) for _ in range(sample))
    for a, b in pairs:
        if a == b or sum(map(abs, sub(a, b))) == 1:
            continue
        ok, case = check(B, a, b)
        n += 1
        count[case] = count.get(case, 0) + 1
        if not ok:
            bad += 1
            if bad < 4:
                print('   FAIL', a, b, case)
    print(f'{name}: pairs {n}, failures {bad}, cases {dict(sorted(count.items()))}', flush=True)
    return bad


def passages(c):
    cells = {(a, k) for a in (0, 1) for k in (1, 2)} | {(a, k) for a in range(c, c + 4) for k in range(3, 7)}
    best = {}

    def go(z, seen):
        for e in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x = (z[0] + e[0], z[1] + e[1])
            if x == (1, 0) and seen:
                best[len(seen)] = best.get(len(seen), 0) + 1
            elif x in cells and x not in seen:
                go(x, seen | {x})
    go((0, 0), frozenset())
    return max(best), best[max(best)]


if __name__ == '__main__':
    print('longest passages (sites, number) for c = -2, -1, 0:', [passages(c) for c in (-2, -1, 0)])
    bad = 0
    full = lambda s: range(0, s + 1)
    for sides in ((20, 20), (20, 27), (40, 40)):
        B = Box((0, 0), sides)
        L = shell(B, [full(s) for s in sides])
        for rep in range(3):
            bad += run(f'd=2, side {sides}, all pairs', B, L, L)
    B = Box((0,) * 3, (20,) * 3)
    L = shell(B, [full(20)] * 3)
    fund = [a for a in L if a[0] >= a[1] >= a[2] and all(t >= 10 for t in a)]
    bad += run(f'd=3, side 20, a in a fundamental domain ({len(fund)} sites), all b ({len(L)} sites)', B, fund, L)
    B = Box((0,) * 4, (20,) * 4)
    near = [0, 1, 2, 4, 5, 6, 7, 10, 13, 14, 15, 16, 18, 19, 20]
    L = shell(B, [near] * 4)
    fund = [a for a in L if a[0] >= a[1] >= a[2] >= a[3] and all(t >= 10 for t in a)]
    bad += run(f'd=4, side 20, positions near faces, edges, corners ({len(fund)} x {len(L)}), random pairs', B, fund, L, 250000)
    close = []
    for a in fund:
        for b in L:
            if 1 < sum(map(abs, sub(a, b))) <= 5:
                close.append((a, b))
    b0 = sum(not check(B, a, b)[0] for a, b in close)
    print(f'd=4, all pairs at l1-distance 2..5: {len(close)}, failures {b0}')
    print('ALL OK' if bad + b0 == 0 else 'FAILURES')
