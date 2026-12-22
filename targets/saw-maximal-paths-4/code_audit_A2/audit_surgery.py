# Curated by Paata Ivanisvili
"""Hostile audit A2: independent brute-force tests (evidence only).
1. The room of Lemma 5.2: all longest passages through the 18 sites.
2. Lemma 4.1 and step (iii) of Lemma 4.2 in small planar boxes: random open sets, one or two links, unique longest open
   filling r, all places with rooms from a small list, surgery at one place and at two disjoint places at once; the
   longest open fillings afterwards are compared with the prediction, and the steps on which they disagree must lie in the rooms.
3. Lemma 5.2: random dense paths outside a cube T in d = 2, 3; minimiser of x_1+|x'|_1/4; contacts of the room."""
import random
import sys
from itertools import combinations, product

rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
D4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
add = lambda a, b: tuple(x + y for x, y in zip(a, b))


def paths(a, b, free):
    """all self-avoiding paths from a to b in the set free (contains a, b)"""
    if a == b:
        yield (a,)
        return
    path, on = [a], {a}

    def go():
        for e in D4:
            x = add(path[-1], e)
            if x in free and x not in on:
                path.append(x)
                if x == b:
                    yield tuple(path)
                else:
                    on.add(x)
                    yield from go()
                    on.discard(x)
                path.pop()
    yield from go()


def fillings(links, free, used=frozenset()):
    if not links:
        yield ()
        return
    (a, b), rest = links[0], links[1:]
    block = {x for l in rest for x in l} | used
    for p in paths(a, b, free - block):
        for f in fillings(rest, free, used | set(p)):
            yield (p,) + f


def longest(links, free, cap=400000):
    best, out, n = -1, [], 0
    for f in fillings(links, free):
        n += 1
        if n > cap:
            return None
        s = sum(map(len, f))
        if s > best:
            best, out = s, [f]
        elif s == best:
            out.append(f)
    return best, out


def passages(u, v, U):
    ps = [p for p in paths(u, v, set(U) | {u, v}) if len(p) > 2]
    if not ps:
        return []
    m = max(map(len, ps))
    return [p for p in ps if len(p) == m]


grid = {(x, y) for x in range(1, 5) for y in range(1, 5)}
room = [p for p in paths((2, 1), (3, 1), grid) if len(p) == 16]
print('1. longest passages through the room of Lemma 5.2:', len(room))

ROOMS = []                                                   # rooms below a step from (0,0) to (1,0), with >= 2 longest passages
for x0, x1, h in product((-2, -1, 0), (1, 2, 3), (1, 2, 3)):
    U = {(x, -y) for x in range(x0, x1 + 1) for y in range(1, h + 1)}
    if len(passages((0, 0), (1, 0), U)) >= 2:
        ROOMS.append(U)
for w in (1, 2):                                              # neck of two sites, then a block (as in Lemma 5.2)
    U = {(0, -1), (1, -1)} | {(x, -y) for x in range(-w, 2 + w) for y in (2, 3, 4)}
    if len(passages((0, 0), (1, 0), U)) >= 2:
        ROOMS.append(U)
ROT = [lambda p: p, lambda p: (-p[1], p[0]), lambda p: (-p[0], -p[1]), lambda p: (p[1], -p[0])]


def places(r, box):
    V = {x for p in r for x in p}
    out = []
    for p in r:
        for a, b in zip(p, p[1:]):
            for u, v in ((a, b), (b, a)):
                d = (v[0] - u[0], v[1] - u[1])
                f = [g for g in ROT if g((1, 0)) == d][0]
                for R in ROOMS:
                    U = {add(u, f(z)) for z in R}
                    N = {add(z, e) for z in U for e in D4} - U
                    if U & V or not (U | N) <= box or (N & V) != {u, v}:
                        continue
                    out.append((u, v, frozenset(U), frozenset(N)))
    return out


def steps(f):
    return {frozenset(s) for p in f for s in zip(p, p[1:])}


tests = double = bad = 0
for trial in range(60000):
    if tests >= 260 and double >= 150:
        break
    long = tests >= 260                                     # second phase: long boxes, two disjoint places at once
    W, H = rnd.choice(((14, 5), (16, 5), (15, 6))) if long else rnd.choice(((8, 8), (9, 7), (10, 6)))
    box = {(x, y) for x in range(W) for y in range(H)}
    border = [z for z in box if z[0] in (0, W - 1) or z[1] in (0, H - 1)]
    k = rnd.choice((1, 1, 2))
    ends = rnd.sample(border, 2 * k)
    if long:
        k = rnd.choice((1, 1, 2))
        ends = [(0, H - 1), (W - 1, H - 1)] + ([(rnd.randrange(3), 0), (W - 1 - rnd.randrange(3), 0)] if k == 2 else [])
    links = [(ends[2 * i], ends[2 * i + 1]) for i in range(k)]
    free = {z for z in box if rnd.random() < (.33 if long else .45)} | set(ends)
    if long:                                                # guarantee a connection along the upper side, with holes elsewhere
        free |= {(x, H - 1) for x in range(W) if rnd.random() < .97}
        if k == 2:
            free |= {(x, 0) for x in range(W) if rnd.random() < .97}
    res = longest(links, free)
    if not res or res[0] < 0 or len(res[1]) != 1:
        continue
    r = res[1][0]
    P = places(r, box)
    if not P:
        continue
    jobs = [] if long else [(q,) for q in rnd.sample(P, min(2, len(P)))]
    two = [(a, b) for a, b in combinations(P, 2) if not (a[2] | a[3] | {a[0], a[1]}) & (b[2] | b[3] | {b[0], b[1]})]
    jobs += rnd.sample(two, min(2, len(two)))
    for S in jobs:
        new = set(free)
        for u, v, U, N in S:
            new |= U
            new -= N - {u, v}
        res2 = longest(links, new)
        if res2 is None:
            continue
        want = {r}
        for u, v, U, N in S:
            nxt = set()
            for f in want:
                for q in passages(u, v, U):
                    g = []
                    for p in f:
                        for i in range(len(p) - 1):
                            if {p[i], p[i + 1]} == {u, v}:
                                mid = q[1:-1] if p[i] == u else q[1:-1][::-1]
                                p = p[:i + 1] + mid + p[i + 1:]
                                break
                        g.append(p)
                    nxt.add(tuple(g))
            want = nxt
        got = set(res2[1])
        diff = set.union(*map(steps, got)) - set.intersection(*map(steps, got))
        inside = all(any(s <= U | {u, v} for u, v, U, N in S) for s in diff)
        each = all(any(s <= U | {u, v} for s in diff) for u, v, U, N in S)
        tests += 1
        double += len(S) == 2
        if got != want or not inside or not each:
            bad += 1
print(f'2. surgeries tested: {tests} (two places at once: {double}), failures: {bad}, rooms used: {len(ROOMS)}')

cnt = bad = 0
for d in (2, 3):
    U_ = [tuple(s * (i == j) for i in range(d)) for j in range(d) for s in (1, -1)]
    C, t = 2, 18
    for trial in range(60 if d == 2 else 40):
        m = t + 14
        ok = lambda x: max(map(abs, x)) <= m and max(map(abs, x)) > t and x[0] > t - 2
        s = [(t + 1 + rnd.randrange(C),) + tuple(rnd.randrange(-3, 4) for _ in range(d - 1))]
        on = set(s)
        for _ in range(6000):                               # growth at both ends with a preference for dense paths
            s.reverse()
            c = [x for x in (add(s[-1], e) for e in U_) if ok(x) and x not in on]
            if c:
                x = min(c, key=lambda x: (sum(add(x, e) not in on and ok(add(x, e)) for e in U_), rnd.random()))
                s.append(x); on.add(x)
        f = lambda x: x[0] + sum(map(abs, x[1:])) / 4
        R = [x for x in s if x[0] >= -t and max(map(abs, x[1:])) <= t]
        y = min(R, key=f)
        i = s.index(y)
        if f(y) > t + C or i in (0, len(s) - 1):
            continue
        a = [tuple(p - q for p, q in zip(z, y)) for z in (s[i - 1], s[i + 1]) if z[0] == y[0]][0]
        e1 = (1,) + (0,) * (d - 1)
        pt = lambda i, h: tuple(y[j] - i * e1[j] + h * a[j] for j in range(d))
        room = {pt(1, 0), pt(1, 1)} | {pt(i, h) for i in range(2, 6) for h in range(-1, 3)}
        touch = {x for z in room for x in (add(z, e) for e in U_) if x in on}
        cnt += 1
        if room & on or touch != {y, add(y, a)}:
            bad += 1
print(f'3. rooms at flat faces tested: {cnt}, failures: {bad}')
