# Independent test of the finite statements of the paper (audit 1): Lemmas 3.1, 4.3, 4.4, 5.2 and the choice of W_L(w) in Section 6.4.
# Written from the text of the paper only. Evidence; no proof uses it. Standard library only.
import itertools, random
rnd = random.Random(1)
def add(x, y, k=1): return tuple(a+k*b for a, b in zip(x, y))
def units(d): return [tuple((s if i == j else 0) for i in range(d)) for j in range(d) for s in (1, -1)]
def nb(x): return [add(x, e) for e in units(len(x))]
def room(u, v, f, c):
    e = add(v, u, -1)
    return {add(add(u, e, a), f, k) for a, k in [(a, k) for a in (0, 1) for k in (1, 2)]+[(a, k) for a in range(c, c+4) for k in range(3, 7)]}
def closed_nb(S): return S | {y for x in S for y in nb(x)}
def orth(e): return [f for f in units(len(e)) if sum(a*b for a, b in zip(e, f)) == 0]
def passages(u, v, U):
    best, cnt = 0, 0; path = [u]; used = {u}
    def rec():
        nonlocal best, cnt
        for y in nb(path[-1]):
            if y == v and len(path) > 1:
                if len(path)-1 > best: best, cnt = len(path)-1, 1
                elif len(path)-1 == best: cnt += 1
            elif y in U and y not in used:
                used.add(y); path.append(y); rec(); path.pop(); used.discard(y)
    rec(); return best, cnt
for c in (-2, -1, 0): print('Lemma 3.1, c = %d: longest passage has %d of 20 sites, number of longest passages %d' % ((c,)+passages((0, 0), (1, 0), room((0, 0), (1, 0), (0, 1), c))))
def is_good(u, v, opn):
    if u not in opn or v not in opn: return False
    return any(not ((closed_nb(room(u, v, f, c)) & opn)-{u, v}) for f in orth(add(v, u, -1)) for c in (-2, -1, 0))
class Box:
    def __init__(s, lo, hi): s.lo, s.hi, s.d = lo, hi, len(lo)
    def near(s, y): return tuple(min(max(a, l), h) for a, l, h in zip(y, s.lo, s.hi))
    def exc(s, y): return sum(abs(a-b) for a, b in zip(y, s.near(y)))
    def has(s, y): return s.near(y) == y
    def I(s, v): return [e for e in units(s.d) if not s.has(add(v, e))]
    def S(s, y): v = s.near(y); return {e for e in units(s.d) if sum(a*b for a, b in zip(e, add(y, v, -1))) > 0}
def shortest(B, v, w):                                   # Lemma 4.3, following its proof
    d = B.d; sg = lambda i: 1 if w[i] > v[i] else -1
    def walk(order):
        p = [v]
        for i in order:
            for _ in range(abs(w[i]-v[i])): p.append(add(p[-1], tuple(sg(i) if k == i else 0 for k in range(d))))
        return p
    def pick(p, f):
        e = add(p[1], p[0], -1)
        for c in (-2, 0):
            U = room(p[0], p[1], f, c)
            if all(B.has(x) for x in U): return p, (p[0], p[1]), U
    E = lambda i, s: tuple(s if k == i else 0 for k in range(d))
    eq = [i for i in range(d) if v[i] == w[i]]
    if eq:
        j = eq[0]; f = next(E(j, s) for s in (1, -1) if B.has(add(v, E(j, s), 6))); return pick(walk(range(d)), f)
    for j in range(d):
        if B.has(add(v, E(j, -sg(j)), 6)): return pick(walk([i for i in range(d) if i != j]+[j]), E(j, -sg(j)))
    for j in range(d):
        if B.has(add(w, E(j, sg(j)), 6)):
            p, s, U = shortest(B, w, v); return p[::-1], s, U
    p = walk([0]+list(range(2, d))+[1]); return p, (p[0], p[1]), room(p[0], p[1], E(1, sg(1)), 0)
def contacts(B, a, b):                                   # Lemma 4.4: returns gamma
    v, w = B.near(a), B.near(b); Sa, Sb = B.S(a), B.S(b)
    if v != w:
        g, h = add(v, min(Sa)), add(w, min(Sb))
        if h in nb(g): return [g, h]
        return [g]+shortest(B, v, w)[0]+[h]
    if not Sa <= Sb and not Sb <= Sa: return [add(v, min(Sa-Sb)), v, add(v, min(Sb-Sa))]
    return [add(v, min(Sa & Sb))]
def test(B, a, b):
    g = contacts(B, a, b); P = [a]+g+[b]; O = set(P)
    if len(O) != len(P) or any(B.exc(x) > 1 for x in g): return False
    ed = {frozenset((x, y)) for x in O for y in nb(x) if y in O}
    return ed == {frozenset(z) for z in zip(P, P[1:])} and any(is_good(x, y, O) for x, y in zip(P, P[1:]))
for d, trials in ((2, None), (3, 1500), (4, 250)):
    n = bad = 0
    for size in ([20]*d, [20]+[23]*(d-1)):
        B = Box((0,)*d, tuple(size))
        if d == 2:
            D2 = [y for y in itertools.product(range(-2, 27), repeat=2) if B.exc(y) == 2]; pairs = itertools.combinations(D2, 2)
        else:
            def rand2():
                while True:
                    y = tuple(rnd.choice([-2, -1, 0, 1, 2, rnd.randrange(3, h-2), h-2, h-1, h, h+1, h+2]) for h in B.hi)
                    if B.exc(y) == 2: return y
            pairs = []
            for _ in range(trials):
                a = rand2(); b = rand2() if rnd.random() < .5 else add(a, tuple(rnd.randrange(-3, 4) for _ in range(d)))
                if a != b and B.exc(b) == 2: pairs.append((a, b))
        for a, b in pairs:
            if b in nb(a): continue
            n += 1; bad += not test(B, a, b)
    print('Lemma 4.4, d = %d: %d pairs of contacts, failures %d' % (d, n, bad))
n = bad = 0
for d in (2, 3, 4):
    B = Box((0,)*d, (20,)*d)
    for _ in range(4000 if d == 2 else 1500):
        v, w = (tuple(rnd.choice([0, 1, 4, 5, 6, 7, 10, 13, 14, 15, 16, 19, 20]) for _ in range(d)) for _ in (0, 1))
        if v == w: continue
        r = shortest(B, v, w); n += 1
        if not r: bad += 1; continue
        p, (x, y), U = r; O = set(p)
        ok = p[0] == v and p[-1] == w and len(p) == sum(abs(a-b) for a, b in zip(v, w))+1 and all(q in nb(z) for z, q in zip(p, p[1:]))
        ok = ok and all(B.has(z) for z in p) and all(B.has(z) for z in U) and not U & O and closed_nb(U) & O == {x, y}
        bad += not ok
print('Lemma 4.3, d = 2, 3, 4: %d pairs, failures %d' % (n, bad))
n = bad = 0                                              # Lemma 5.2: only the values of phi matter; every site z in B(y,9) with phi(z) >= phi(y) may belong to s
for d in (2, 3, 4):
    for yp in itertools.product((-3, -1, 0, 1, 2), repeat=d-1):
        y = (50,)+yp; phi = lambda x: 4*x[0]+sum(map(abs, x[1:]))
        for a in units(d):
            if a[0] or phi(add(y, a)) < phi(y): continue
            U = room(y, add(y, a), (-1,)+(0,)*(d-1), -1); n += 1
            bad += not (all(phi(x) < phi(y) for x in closed_nb(U)-{y, add(y, a)}) and max(abs(p-q) for x in closed_nb(U) for p, q in zip(x, y)) <= 9)
print('Lemma 5.2: %d steps (d = 2, 3, 4), failures %d' % (n, bad))
bad = 0
for L in (4, 10):                                        # Section 6.4, one coordinate: n = floor(m/L)-3 consecutive blocks, b_z^+ in w, all x with B(x,4L) in w covered
    for m in range(8*L, 11*L):
        for s in range(L):
            ok = [z for z in range(-3, 20) if L*z-L >= s and L*z+2*L-1 <= s+m-1]; k = m//L-3
            need = {x//L for x in range(s+4*L, s+m-4*L)}
            bad += not any(need <= set(ok[i:i+k]) for i in range(len(ok)-k+1))
print('Section 6.4, choice of W: failures %d' % bad)
