# Tests for constructor_A2.md (evidence only, no proof uses them).  Standard library only.
# 1. number of longest passages of the room U of Lemma 5.2;  2. Lemma 5.2 on random dense paths in d = 2, 3;
# 3. Lemma 4.1: brute force over all open fillings of one link in small planar boxes, before and after the surgery.
import random, sys, time
sys.setrecursionlimit(10000)
rnd = random.Random(20261222)
def nbrs(x):
    for i in range(len(x)):
        for s in (1, -1):
            yield x[:i]+(x[i]+s,)+x[i+1:]
def room(y, a, up):                         # up = direction from y into the empty region (= -e_1)
    p = lambda i, h: tuple(c+i*u+h*b for c, u, b in zip(y, up, a))
    return {p(1, 0), p(1, 1)} | {p(i, h) for i in range(2, 6) for h in range(-1, 3)}
def longest(sites, x, z, limit=None):
    best, out, cnt = -1, [], 0
    path, used = [x], {x}
    def rec():
        nonlocal best, out, cnt
        cnt += 1
        if limit and cnt > limit: raise TimeoutError
        c = path[-1]
        if c == z:
            if len(path) > best: best, out = len(path), []
            if len(path) == best: out.append(tuple(path))
            return
        for n in nbrs(c):
            if n in sites and n not in used:
                path.append(n); used.add(n); rec(); path.pop(); used.discard(n)
    rec(); return best, out
# 1
y, a = (0, 0), (0, 1); U = room(y, a, (-1, 0))
best, out = longest(U | {y, (0, 1)}, y, (0, 1))
print('1. room: %d sites, longest passage uses %d of them, number of longest passages %d' % (len(U), best-2, len(out)))
# 2
def backbite(box, steps):
    d = len(box); L = [tuple(rnd.randrange(b) for b in box)]
    for _ in range(steps):
        if rnd.random() < .5: L.reverse()
        n = rnd.choice(list(nbrs(L[-1])))
        if not all(0 <= c < b for c, b in zip(n, box)): continue
        if n in S_of(L):
            i = L.index(n); L = L[:i+1]+L[i+1:][::-1]
        else: L.append(n)
        cache[0] = None
    return L
cache = [None]
def S_of(L):
    if cache[0] is None or len(cache[0]) != len(L): cache[0] = set(L)
    return cache[0]
tests = bad = 0
for box in ((12, 25), (9, 21, 21)):
    for rep in range(60 if len(box) == 2 else 12):
        cache[0] = None; L = backbite(box, 3000 if len(box) == 2 else 6000); S = set(L)
        mid = tuple(b//2+rnd.randrange(-3, 4) for b in box[1:])
        f = lambda x: 4*x[0]+sum(abs(c-m) for c, m in zip(x[1:], mid))
        yy = min(S, key=f); i = L.index(yy)
        if i in (0, len(L)-1) or any(not 3 <= c <= b-4 for c, b in zip(yy[1:], box[1:])): continue
        up = (-1,)+(0,)*(len(box)-1); ok = False
        for w in (L[i-1], L[i+1]):
            aa = tuple(p-q for p, q in zip(w, yy))
            if aa[0] == 0:
                R = room(yy, aa, up)
                con = {n for r in R for n in nbrs(r)} & S
                ok = ok or (not (R & S) and con == {yy, w})
        tests += 1; bad += not ok
print('2. flat face: %d random paths tested (d = 2 and 3), failures %d' % (tests, bad))
# 3
done = fail = 0; t0 = time.time()
while done < 150 and time.time()-t0 < 150:
    H, W = 9, 9
    opn = {(i, j) for i in range(H) for j in range(W) if rnd.random() < .62}
    x, z = (H-1, rnd.randrange(W)), (rnd.randrange(3, H), rnd.choice([0, W-1])); opn |= {x, z}
    if x == z: continue
    try: b0, r0 = longest(opn, x, z, 200000)
    except TimeoutError: continue
    if len(r0) != 1: continue
    r = r0[0]; V = set(r); places = []
    for u, v in zip(r, r[1:]):
        aa = (v[0]-u[0], v[1]-u[1])
        for up in ((aa[1], aa[0]), (-aa[1], -aa[0])):
            R = room(u, aa, up); con = {n for q in R for n in nbrs(q)}-R
            if all(0 <= q[0] < H and 0 <= q[1] < W for q in R | con) and not (R & V) and con & V == {u, v}: places.append((u, v, R, con))
    if not places: continue
    u, v, R, con = rnd.choice(places); new = (opn | R) - (con - {u, v})
    try: b1, r1 = longest(new, x, z, 3000000)
    except TimeoutError: continue
    pb, pp = longest(R | {u, v}, u, v); i = r.index(u)
    pred = {r[:i]+p+r[i+2:] for p in pp}
    done += 1; fail += not (b1 == b0+pb-2 and set(r1) == pred)
print('3. exact surgery: %d random boxes with a unique longest filling and a place, failures %d' % (done, fail))
