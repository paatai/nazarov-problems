"""Exact check for the B'''(iv) example of constructor_A.md, section 10 (tricosm):
S = {t^+-15, (e1 t^10)^+-1, (2e1 t^10)^+-1, (t^6)^+-1}, a = t^15 (central), E = even elements of S.

1. S generates Gamma (h(S) generates Z and the translation lattice <S> cap Z^2 is Z^2).
2. Q = Gamma/<a> = Z^2 x|_rho Z/15, N = image of Z^2, F = Q/2N = (Z/2)^2 x|_rho Z/15 (60 elements).  The graph G_F with
   edges {f, f e}, e in E-bar, is connected and has a perfect matching (found by backtracking).
3. Lift: every q in a box of Q is matched to q e (class edge {f, f e} read from the class f of q) or q e^-1; the rule
   is an involution without fixed points on the box (away from its boundary), and each pair is {q, q s} with s in E.
"""

from math import gcd

from helical_algebra import Group, apply

T = Group('tri')
M = 15
E = [((1, 0), 10), ((2, 0), 10), ((0, 0), 6)]
E = E + [T.inv(e) for e in E]
S = [((0, 0), 15), ((0, 0), -15)] + E


def qmul(x, y):
    (v, n), (w, k) = x, y
    rw = apply(T.R(n), w)
    return ((v[0] + rw[0], v[1] + rw[1]), (n + k) % M)


def red(x):
    return ((x[0][0] % 2, x[0][1] % 2), x[1] % M)


def lattice_ok():
    g = 0
    for s in S:
        g = gcd(g, s[1])
    # element of h-exponent 1: words in S found by BFS on t-exponents with translation tracked
    frontier, seen = [((0, 0), 0)], {((0, 0), 0)}
    t1 = None
    for _ in range(6):
        nxt = []
        for x in frontier:
            for s in S:
                y = T.mul(x, s)
                if y not in seen and abs(y[1]) <= 60:
                    seen.add(y)
                    nxt.append(y)
                    if y[1] == 1 and t1 is None:
                        t1 = y
        frontier = nxt
    vecs = []
    for s in S:
        tau = T.mul(s, T.pow(t1, -s[1]))[0]
        vecs += [tau, apply(T.R(1), tau)]
    d = 0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            d = gcd(d, abs(vecs[i][0] * vecs[j][1] - vecs[i][1] * vecs[j][0]))
    return g == 1 and t1 is not None and d == 1


def perfect_matching(V, nbrs):
    match = {}

    def rec():
        free = [v for v in V if v not in match]
        if not free:
            return True
        v = min(free, key=lambda x: sum(1 for y in nbrs[x] if y not in match))
        for y, e in nbrs[v]:
            if y not in match:
                match[v], match[y] = (y, e, 1), (v, e, -1)
                if rec():
                    return True
                del match[v], match[y]
        return False

    return match if rec() else None


def main():
    bad = 0
    gen = lattice_ok()
    print('S generates Gamma:', gen)
    bad += not gen
    F = [((x, y), n) for x in range(2) for y in range(2) for n in range(M)]
    Eb = [red((e[0], e[1] % M)) for e in E]
    nbrs = {f: [] for f in F}
    for f in F:
        for e, eb in zip(E, Eb):
            g = red(qmul(f, eb))
            if g != f:
                nbrs[f].append((g, e))
    comp, stack = {F[0]}, [F[0]]
    while stack:
        f = stack.pop()
        for g, _ in nbrs[f]:
            if g not in comp:
                comp.add(g)
                stack.append(g)
    print('|F| = %d, G_F connected: %s' % (len(F), len(comp) == len(F)))
    bad += len(comp) != len(F)
    match = perfect_matching(F, {f: [(g, e) for g, e in nbrs[f] if red(qmul(f, red((e[0], e[1] % M)))) == g]
                                    for f in F})
    print('perfect matching of G_F found:', match is not None)
    bad += match is None
    B = 6
    box = [((x, y), n) for x in range(-B, B + 1) for y in range(-B, B + 1) for n in range(M)]
    inner = [q for q in box if abs(q[0][0]) <= B - 4 and abs(q[0][1]) <= B - 4]

    def partner(q):
        g, e, sgn = match[red(q)]
        s = e if sgn == 1 else T.inv(e)
        return qmul(q, (s[0], s[1] % M)), s

    nbad = 0
    for q in inner:
        p, s = partner(q)
        pp, _ = partner(p)
        nbad += pp != q or p == q or s not in E
    print('lift on %d elements of Q: bad=%d' % (len(inner), nbad))
    bad += nbad
    print('TOTAL bad =', bad)


if __name__ == '__main__':
    main()
