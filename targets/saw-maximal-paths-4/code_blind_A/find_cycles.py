# Curated by Paata Ivanisvili
"""Statement 4: search for the cycles.

Sites (t,x,y), t in Z/T, x,y in Z/L, 3 | L; unvisited: x = y = 1 mod 3.  Forced structure (see the report): a site
next to an unvisited line (type A) has no cycle edge in the t direction and cannot be crossed straight; so in every
plane and around every unvisited line the 8 surrounding sites A,D,A,D,... are matched clockwise or counterclockwise,
every A is joined to the A of the neighbouring line, and every D has exactly one further cycle edge, to another D.
The search merges the cycles of such a 2-factor by plaquette flips of the D-D matching; if this is blocked, it
perturbs the 2-factor near the smallest cycle (flip or change of orientation), merges again and keeps the better one.
Output: cycles.txt, one line per size: T L start steps (letters t T x X y Y for +-1 in the three coordinates).
"""
import random
import sys

RING = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]      # A, D, A, D, ... around a line


def search(T, L, seed):
    rnd = random.Random(seed)
    adj = {}

    def add(a, b):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)

    def rem(a, b):
        adj[a].discard(b)
        adj[b].discard(a)

    centres = [(x, y) for x in range(1, L, 3) for y in range(1, L, 3)]
    ring = lambda t, c: [(t, (c[0] + a) % L, (c[1] + b) % L) for a, b in RING]
    orient = {}
    for t in range(T):
        for c in centres:
            r = ring(t, c)
            o = orient[t, c] = rnd.choice((1, -1))
            for i in (0, 2, 4, 6):
                add(r[i], r[(i + o) % 8])
            add(r[0], (t, (c[0] + 2) % L, c[1]))
            add(r[2], (t, c[0], (c[1] + 2) % L))
    blocks = [[((x + a) % L, (y + b) % L) for a, b in ((1, 1), (2, 1), (2, 2), (1, 2))] for x, y in centres]
    for t in range(T):
        for b in blocks:
            add((t,) + b[0], (t,) + b[1])
            add((t,) + b[2], (t,) + b[3])
    plaq = []
    for b in blocks:
        for t in range(T):
            plaq.append(tuple((t,) + s for s in b))
            for i in range(4):
                u, v = b[i], b[(i + 1) % 4]
                plaq.append(((t,) + u, (t,) + v, ((t + 1) % T,) + v, ((t + 1) % T,) + u))

    def labels():
        lab, k = {}, 0
        for s in adj:
            if s in lab:
                continue
            stack = [s]
            lab[s] = k
            while stack:
                a = stack.pop()
                for b in adj[a]:
                    if b not in lab:
                        lab[b] = k
                        stack.append(b)
            k += 1
        return lab, k

    around = {}
    for pl in plaq:
        for s in pl:
            around.setdefault(s, []).append(pl)

    def pairs(pl):
        a, b, c, d = pl
        for p, q, r, s in ((a, b, c, d), (b, c, d, a)):
            if q in adj[p] and s in adj[r]:
                yield p, q, r, s

    def flip(p, q, r, s):
        rem(p, q); rem(r, s); add(q, r); add(s, p)

    def merge_all(lab, k):
        while k > 1:
            for pl in rnd.sample(plaq, len(plaq)):
                hit = [e for e in pairs(pl) if lab[e[0]] != lab[e[2]]]
                if hit:
                    flip(*hit[0])
                    break
            else:
                return lab, k
            lab, k = labels()
        return lab, k

    lab, k = merge_all(*labels())
    for step in range(3000):
        if k == 1:
            break
        saved, so, sl, sk = {v: set(n) for v, n in adj.items()}, dict(orient), lab, k
        size = {}
        for v in lab.values():
            size[v] = size.get(v, 0) + 1
        small = min(size, key=size.get)                   # perturb near the smallest cycle, then merge again
        site = rnd.choice([v for v in lab if lab[v] == small])
        t = (site[0] + rnd.choice((-1, 0, 0, 1))) % T
        near = [c for c in centres if all(min((site[i + 1] - c[i]) % L, (c[i] - site[i + 1]) % L) <= 2 for i in (0, 1))]
        if near and rnd.random() < .6:
            c = rnd.choice(near)
            r, o = ring(t, c), orient[t, c]
            for i in (0, 2, 4, 6):
                rem(r[i], r[(i + o) % 8])
            for i in (0, 2, 4, 6):
                add(r[i], r[(i - o) % 8])
            orient[t, c] = -o
        else:
            for pl in rnd.sample(around.get(site, plaq[:1]), 1):
                hit = list(pairs(pl))
                if hit:
                    flip(*rnd.choice(hit))
        lab, k = merge_all(*labels())
        if k > sk:
            adj.clear(); adj.update(saved); orient.update(so); lab, k = sl, sk
    if k != 1:
        return None
    start = (0, 0, 0)
    path, prev, cur = [start], None, start
    while True:
        nxt = [b for b in sorted(adj[cur]) if b != prev][0]
        prev, cur = cur, nxt
        if cur == start:
            break
        path.append(cur)
    return path


def word(path, T, L):
    N, out = (T, L, L), []
    for a, b in zip(path, path[1:] + path[:1]):
        for i in range(3):
            if (b[i] - a[i]) % N[i] == 1:
                out.append('txy'[i])
            elif (a[i] - b[i]) % N[i] == 1:
                out.append('TXY'[i])
    return ''.join(out)


if __name__ == '__main__':
    lines = ['Curated by Paata Ivanisvili']
    for T, L in ((6, 6), (6, 9), (9, 12), (12, 12)):
        for seed in range(1, 200):
            p = search(T, L, seed)
            if p:
                break
        else:
            sys.exit(f'no cycle found for {T},{L}')
        print(T, L, 'seed', seed, 'length', len(p), flush=True)
        lines.append(f'{T} {L} 0,0,0 {word(p, T, L)}')
        open('cycles.txt', 'w').write('\n'.join(lines) + '\n')
