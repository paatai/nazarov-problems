# Curated by Paata Ivanisvili
"""Statement 4: search for the cycles.

Sites (t,x,y), t in Z/T, x,y in Z/L, 3 | L; unvisited: x = y = 1 mod 3.  Forced structure (see the report): a site
next to an unvisited line (type A) has no cycle edge in the t direction and cannot be crossed straight; so in every
plane and around every unvisited line the 8 surrounding sites A,D,A,D,... are matched clockwise or counterclockwise,
every A is joined to the A of the neighbouring line, and every D has exactly one further cycle edge, to another D.
The search merges the cycles of such a 2-factor by plaquette flips of the D-D matching and by changes of orientation.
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

    lab, k = labels()
    for step in range(20000):
        if k == 1:
            break
        rnd.shuffle(plaq)
        merged = False
        for a, b, c, d in plaq:
            for p, q, r, s in ((a, b, c, d), (b, c, d, a)):
                if q in adj[p] and s in adj[r] and lab[p] != lab[r]:
                    rem(p, q); rem(r, s); add(q, r); add(s, p)
                    merged = True
                    break
            if merged:
                break
        if not merged:
            t, c = rnd.randrange(T), rnd.choice(centres)
            r, o = ring(t, c), orient[t, c]
            for i in (0, 2, 4, 6):
                rem(r[i], r[(i + o) % 8])
            for i in (0, 2, 4, 6):
                add(r[i], r[(i - o) % 8])
            orient[t, c] = -o
        lab, k = labels()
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
