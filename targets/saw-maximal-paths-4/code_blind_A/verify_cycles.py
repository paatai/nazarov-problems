# Curated by Paata Ivanisvili
"""Statement 4: independent check of cycles.txt, directly from the definitions (no use of the structure in the search)."""
STEP = {'t': (1, 0, 0), 'T': (-1, 0, 0), 'x': (0, 1, 0), 'X': (0, -1, 0), 'y': (0, 0, 1), 'Y': (0, 0, -1)}
UNIT = list(STEP.values())
ok_all = True
for line in open('cycles.txt').read().splitlines()[1:]:
    T, L, start, w = line.split()
    T, L = int(T), int(L)
    N = (T, L, L)
    add = lambda a, b: tuple((u + v) % n for u, v, n in zip(a, b, N))
    dot = lambda a, b: sum(u * v for u, v in zip(a, b))
    path = [tuple(map(int, start.split(',')))]
    for c in w:
        path.append(add(path[-1], STEP[c]))
    closed = path.pop() == path[0]
    n = len(path)
    vis = set(path)
    unvisited = {(t, x, y) for t in range(T) for x in range(L) for y in range(L)} - vis
    want = {(t, x, y) for t in range(T) for x in range(1, L, 3) for y in range(1, L, 3)}
    simple = len(vis) == n
    detours = flips = turns = 0
    for i in range(n):
        x, v = path[i], STEP[w[i]]
        y = add(x, v)
        for e in UNIT:
            if dot(e, v) == 0 and add(x, e) in unvisited and add(y, e) in unvisited:
                detours += 1
        a = STEP[w[i - 1]]                                  # step into x; x is the middle site of (x-a, x, x+v)
        if dot(a, v) == 0:
            turns += 1
            if add(x, tuple(q - p for p, q in zip(a, v))) in unvisited:
                flips += 1
        elif a != v:
            simple = False                                  # immediate reversal
    good = closed and simple and unvisited == want and detours == 0 and flips == 0
    ok_all &= good
    nb = sorted({sum(add(o, e) in vis for e in UNIT) for o in unvisited})
    print(f'(T,L)=({T},{L}): cycle of {n} sites, closed {closed}, simple {simple}, unvisited set as required {unvisited == want}, '
          f'detours {detours}, corner flips {flips}, turns {turns}, visited neighbours of an unvisited site {nb}: {"OK" if good else "FAIL"}')
print('ALL OK' if ok_all else 'FAILURE')
