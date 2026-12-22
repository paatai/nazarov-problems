# Curated by Paata Ivanisvili
"""Tests of the finite combinatorial statements of Sections 3, 4 and 5, written from the text of the paper.  Evidence only.

1. Lemma 3.1: number of longest passages through the rooms, by enumeration.
2. Lemma 5.2: the values of phi on N[U] for the room at a flat face, for all small y' and all directions a, d = 2, 3, 4.
3. Lemma 4.3 and Lemma 4.4: the paths, steps and rooms of the proofs, for all pairs of contacts of a box (d = 2) and random pairs (d = 3, 4).
usage: python3 local_check.py [number of random pairs]
"""
import itertools
import random
import sys


def add(x, y, k=1):
    return tuple(a + k * b for a, b in zip(x, y))


def units(d):
    for i in range(d):
        for s in (1, -1):
            yield tuple(s if j == i else 0 for j in range(d))


def nb(x):
    for u in units(len(x)):
        yield add(x, u)


def room(u, v, f, c):
    e = add(v, u, -1)
    cells = [(a, k) for a in (0, 1) for k in (1, 2)] + [(a, k) for a in range(c, c + 4) for k in range(3, 7)]
    return {add(add(u, e, a), f, k) for a, k in cells}


def closed_nb(S):
    return set(S) | {y for x in S for y in nb(x)}


def passages(u, v, U):
    best, count = 0, 0
    stack = [(u, frozenset([u]))]
    while stack:
        x, seen = stack.pop()
        for y in nb(x):
            if y == v and len(seen) > 1:
                n = len(seen) + 1
                if n > best:
                    best, count = n, 0
                count += n == best
            elif y in U and y not in seen:
                stack.append((y, seen | {y}))
    return best, count


def test_rooms():
    out = []
    for c in (-2, -1, 0):
        U = room((0, 0), (1, 0), (0, 1), c)
        assert len(U) == 20 and max(max(map(abs, x)) for x in closed_nb(U)) <= 7
        assert U == room((1, 0), (0, 0), (0, 1), -2 - c)
        best, count = passages((0, 0), (1, 0), U)
        assert best == 22 and count >= 2
        out.append(count)
    print('Lemma 3.1: all rooms have 20 sites, longest passages with 22 sites; their numbers for c = -2, -1, 0:', out)


def test_face():
    n = 0
    for d in (2, 3, 4):
        phi = lambda x: 4 * x[0] + sum(map(abs, x[1:]))                  # 4 phi
        for yp in itertools.product(range(-3, 4), repeat=d - 1):
            y = (0,) + yp
            for a in units(d):
                if a[0] or phi(add(y, a)) != phi(y) + 1:
                    continue
                v = add(y, a)
                U = room(y, v, (-1,) + (0,) * (d - 1), -1)
                N = closed_nb(U)
                assert {y, v} <= N and y not in U and v not in U
                assert all(phi(z) < phi(y) for z in N - {y, v})
                assert all(max(map(abs, add(z, y, -1))) <= 9 for z in N)
                n += 1
    print('Lemma 5.2: phi < phi(y) on N[U] except for y and y+a, %d cases' % n)


class Box:
    def __init__(self, l, r):
        self.l, self.r, self.d = l, r, len(l)

    def v(self, y):
        return tuple(min(max(t, a), b) for t, a, b in zip(y, self.l, self.r))

    def D(self, y):
        return sum(map(abs, add(y, self.v(y), -1)))

    def S(self, y):
        w = add(y, self.v(y), -1)
        return [tuple((t > 0) - (t < 0) if j == i else 0 for j in range(self.d)) for i, t in enumerate(w) if t]

    def inside(self, x):
        return self.D(x) == 0


def choose_c(B, v, e):
    cs = [c for c in (-2, 0) if all(B.inside(add(v, e, a)) for a in range(c, c + 4))]
    assert cs
    return random.choice(cs)


def monotone(v, w, order):
    p = [v]
    for i, s in order:
        p.append(add(p[-1], tuple(s if j == i else 0 for j in range(len(v)))))
    assert p[-1] == w
    return p


def shortest(B, v, w):
    """Lemma 4.3: path from v to w, step and room"""
    d = B.d
    sg = [(b > a) - (b < a) for a, b in zip(v, w)]
    moves = [(i, sg[i]) for i in range(d) for _ in range(abs(w[i] - v[i]))]
    same = [j for j in range(d) if v[j] == w[j]]
    unit = lambda i, s: tuple(s if j == i else 0 for j in range(d))
    if same:
        j = random.choice(same)
        f = random.choice([unit(j, s) for s in (1, -1) if all(B.inside(add(v, unit(j, s), k)) for k in range(7))])
        random.shuffle(moves)
        g = monotone(v, w, moves)
        e = unit(*moves[0])
        return g, (v, add(v, e)), room(v, add(v, e), f, choose_c(B, v, e))
    for a, b, flip in ((v, w, False), (w, v, True)):
        s2 = [(q > p) - (q < p) for p, q in zip(a, b)]
        good = [j for j in range(d) if all(B.inside(add(a, unit(j, -s2[j]), k)) for k in range(7))]
        if good:
            j = random.choice(good)
            mv = [(i, s2[i]) for i in range(d) for _ in range(abs(b[i] - a[i]))]
            first = random.choice([m for m in mv if m[0] != j])
            mv.remove(first); random.shuffle(mv)
            g = monotone(a, b, [first] + mv)
            e = unit(*first)
            st = (a, add(a, e))
            U = room(a, add(a, e), unit(j, -s2[j]), choose_c(B, a, e))
            return (g[::-1] if flip else g), st, U
    one = [m for m in moves if m[0] == 0]; two = [m for m in moves if m[0] == 1]; rest = [m for m in moves if m[0] > 1]
    random.shuffle(rest)
    g = monotone(v, w, one + rest + two)
    e, f = unit(0, sg[0]), unit(1, sg[1])
    return g, (v, add(v, e)), room(v, add(v, e), f, 0)


def contacts(B, a, b):
    """Lemma 4.4: gamma, the good edge and its room"""
    va, vb, Sa, Sb = B.v(a), B.v(b), B.S(a), B.S(b)
    neg = lambda x: tuple(-t for t in x)
    if va != vb:
        i, k = random.choice(Sa), random.choice(Sb)
        g, h = add(va, i), add(vb, k)
        if h in set(nb(g)):
            e = add(h, g, -1)
            return 'I.1', [g, h], (g, h), room(g, h, neg(i), choose_c(B, va, e))
        p, st, U = shortest(B, va, vb)
        assert all(B.inside(x) for x in p) and U <= {x for x in U if B.inside(x)}
        assert not U & set(p) and closed_nb(U) & set(p) == set(st)
        return 'I.2', [g] + p + [h], st, U
    A1, A2 = [x for x in Sa if x not in Sb], [x for x in Sb if x not in Sa]
    if A1 and A2:
        i, k = random.choice(A1), random.choice(A2)
        g, h = add(va, i), add(va, k)
        return 'II.1', [g, va, h], (g, va), room(g, va, neg(k), 0)
    y, z = (a, b) if len(Sa) == 1 else (b, a)
    i = B.S(y)[0]
    k = [x for x in B.S(z) if x != i][0]
    g = add(va, i)
    assert y == add(va, i, 2) and z == add(add(va, i), k)
    return 'II.2', [g], (g, z), room(g, z, neg(i), -2)


def check(B, a, b):
    case, gamma, st, U = contacts(B, a, b)
    path = [a] + gamma + [b]
    op = set(path)
    assert len(op) == len(path) and all(B.D(x) <= 1 for x in gamma)
    for i, x in enumerate(path):
        assert {y for y in nb(x) if y in op} == {path[j] for j in (i - 1, i + 1) if 0 <= j < len(path)}
    N = closed_nb(U)
    assert all(B.D(x) <= 2 for x in N) and all(B.D(x) <= 1 for x in U)
    assert N & op == set(st) and not U & op
    assert any(set(st) == {path[i], path[i + 1]} for i in range(len(path) - 1))
    return case


def distance_two(B):
    rng = [range(l - 2, r + 3) for l, r in zip(B.l, B.r)]
    return [y for y in itertools.product(*rng) if B.D(y) == 2]


if __name__ == '__main__':
    random.seed(7)
    number = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
    test_rooms()
    test_face()
    for sides in ((20, 20), (20, 23), (40, 40)):
        B = Box((0, 0), sides)
        P = distance_two(B)
        cases = {}
        for a in P:
            for b in P:
                if a != b and b not in set(nb(a)):
                    c = check(B, a, b)
                    cases[c] = cases.get(c, 0) + 1
        print('Lemmas 4.3, 4.4: box %s, all %d pairs, cases %s: no failure' % (sides, sum(cases.values()), dict(sorted(cases.items()))), flush=True)
    for d, side, number in ((3, 20, number), (4, 20, number // 5)):
        B = Box((0,) * d, (side,) * d)
        cases, n = {}, 0
        def rnd():
            while True:
                y = tuple(random.choice([-2, -1, 0, 1, 5, 10, 15, side - 1, side, side + 1, side + 2, random.randint(0, side)]) for _ in range(d))
                if B.D(y) == 2:
                    return y
        while n < number:
            a = rnd()
            b = rnd() if random.random() < .5 else random.choice([y for y in (add(a, z) for z in itertools.product((-2, -1, 0, 1, 2), repeat=d)) if B.D(y) == 2])
            if a != b and b not in set(nb(a)):
                c = check(B, a, b)
                cases[c] = cases.get(c, 0) + 1
                n += 1
        print('Lemmas 4.3, 4.4: d = %d, side %d, %d random pairs, cases %s: no failure' % (d, side, n, dict(sorted(cases.items()))), flush=True)
