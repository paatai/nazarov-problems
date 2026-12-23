# Curated by Paata Ivanisvili
"""Checks of the deterministic steps in the report (evidence only, the proofs do not use them).
A. Statement 3: all self-avoiding paths with n <= 13 sites in Z^2; dense random paths in small boxes of Z^3.
B. Lemma 1: free moves along paths without shortcuts (d = 2, 3), all subsets give different paths with n sites.
C. Lemma 4: opening the non-maximal sites of a maximal path creates only maximal paths (small n, all paths)."""
import random
from itertools import combinations

rnd = random.Random(5)
add = lambda a, b: tuple(u + v for u, v in zip(a, b))
sub = lambda a, b: tuple(u - v for u, v in zip(a, b))
neg = lambda a: tuple(-u for u in a)
dot = lambda a, b: sum(u * v for u, v in zip(a, b))
units = lambda d: [tuple((s if i == j else 0) for i in range(d)) for j in range(d) for s in (1, -1)]


def saws(n, d):
    U, path, on = units(d), [(0,) * d], {(0,) * d}

    def go():
        if len(path) == n:
            yield tuple(path)
            return
        for e in U:
            x = add(path[-1], e)
            if x not in on:
                path.append(x); on.add(x)
                yield from go()
                path.pop(); on.discard(x)
    yield from go()


def stuck_sites(s, d):
    """sites o that satisfy the hypotheses of Statement 3 (everything open), with the number of neighbours in s"""
    U, on, n = units(d), set(s), len(s)
    ends = {add(v, e) for v in (s[0], s[-1]) for e in U}
    cand = {add(v, e) for v in s for e in U} - on - ends
    for i in range(n - 1):
        v = sub(s[i + 1], s[i])
        for e in U:
            if dot(e, v) == 0:
                a, b = add(s[i], e), add(s[i + 1], e)
                if a not in on and b not in on:
                    cand -= {a, b}
        if i and dot(v, sub(s[i], s[i - 1])) == 0:
            cand.discard(add(s[i - 1], v))
    return [(o, sum(add(o, e) in on for e in U)) for o in cand]


print('A. d=2, all paths:', end=' ')
cnt, low, ex = 0, 9, None
for n in range(4, 14):
    for s in saws(n, 2):
        for o, k in stuck_sites(s, 2):
            cnt += 1
            if k < low:
                low, ex = k, (s, o)
print(f'{cnt} instances with n <= 13' + (f', smallest number of neighbours {low}' if cnt else ''))
spiral = [(2, 0), (1, 0), (1, 1), (1, 2), (0, 2), (0, 1), (-1, 1), (-2, 1), (-2, 0), (-1, 0), (-1, -1), (-1, -2), (0, -2), (0, -1), (1, -1)]
assert len(set(spiral)) == 15 and all(sum(abs(u) for u in sub(a, b)) == 1 for a, b in zip(spiral, spiral[1:]))
print('A. d=2, the spiral with 15 sites around o=(0,0): (o, number of neighbours) =', [x for x in stuck_sites(spiral, 2) if x[0] == (0, 0)])
hist, best = {}, None
for m in (4, 5, 6):
    U = units(3)
    box = lambda x: all(0 <= c < m for c in x)
    s = [(0, 0, 0)]
    for step in range(60000):                              # backbite moves with growth: dense paths in a box
        if rnd.random() < .5:
            s.reverse()
        x = add(s[-1], rnd.choice(U))
        if not box(x):
            continue
        if x in s:
            i = s.index(x)
            if i < len(s) - 2:
                s[i + 1:] = s[i + 1:][::-1]
        elif len(s) < m ** 3 * .97:
            s.append(x)
        if step % 20 == 0:
            for o, k in stuck_sites(s, 3):
                hist[k] = hist.get(k, 0) + 1
                if k == 3 and best is None and box(o):
                    best = (o, [add(o, e) for e in U if add(o, e) in s])
print('A. d=3, dense random paths: number of neighbours -> instances', dict(sorted(hist.items())), ' example with three:', best)


def moves(s, d, closed=frozenset()):
    """index -> (kind, new sites) for a free move at that index, all new sites off the path and not closed"""
    U, on, out = units(d), set(s), {}
    for i in range(1, len(s) - 1):
        v = sub(s[i + 1], s[i])
        for e in U:
            if dot(e, v) == 0:
                R = (add(s[i], e), add(s[i + 1], e))
                if not (set(R) & on) and not (set(R) & closed):
                    out[i] = ('D', R)
                    break
        else:
            if dot(v, sub(s[i], s[i - 1])) == 0:
                R = (add(s[i - 1], v),)
                if R[0] not in on and R[0] not in closed:
                    out[i] = ('F', R)
    return out


def induced(n, d):
    U = units(d)
    while True:
        s, on = [(0,) * d], {(0,) * d}
        while len(s) < n:
            c = [x for x in (add(s[-1], e) for e in U) if x not in on and sum(add(x, e) in on for e in U) == 1]
            if not c:
                break
            s.append(rnd.choice(c)); on.add(s[-1])
        if len(s) == n:
            return s


bad = tested = 0
for d in (2, 3):
    for _ in range(300):
        n = 40
        s = induced(n, d)
        mv = moves(s, d)
        if len(mv) != n - 2:
            bad += 1
        J, used = [], set()
        for i in sorted(mv):
            if i <= n // 2 and not (set(mv[i][1]) & used) and (not J or i - J[-1] >= 2) and len(J) < 8:
                J.append(i); used |= set(mv[i][1])
        seen = set()
        for r in range(len(J) + 1):
            for B in combinations(J, r):
                t = []
                for i, x in enumerate(s):
                    if i in B and mv[i][0] == 'F':
                        t.append(mv[i][1][0])
                    else:
                        t.append(x)
                        if i in B:
                            t += mv[i][1]
                t = t[:n]
                if len(set(t)) != n or any(sum(abs(u - v) for u, v in zip(a, b)) != 1 for a, b in zip(t, t[1:])):
                    bad += 1
                seen.add(tuple(t))
        tested += 1
        if len(seen) != 2 ** len(J):
            bad += 1
print(f'B. paths without shortcuts tested: {tested}, failures {bad}')

bad = tested = 0
for d, n in ((2, 9), (3, 6)):
    allp = list(saws(n, d))
    for _ in range(40 if d == 2 else 20):
        w = {}
        for s in allp:
            for x in s:
                w.setdefault(x, None)
        for x in w:
            w[x] = rnd.choices((3, 2, 0), (.75, .15, .1))[0]
        W = [sum(w[x] for x in s) for s in allp]
        top = max(W)
        maxi = [s for s, v in zip(allp, W) if v == top]
        for pi in rnd.sample(maxi, min(3, len(maxi))):
            A = {x for x in pi if w[x] < 3}
            opened = [i for i, s in enumerate(allp) if all(w[x] == 3 or x in A for x in s)]
            tested += 1
            if not opened or any(W[i] != top for i in opened) or len(opened) > len(maxi):
                bad += 1
print(f'C. maximal paths tested: {tested}, failures {bad}')
