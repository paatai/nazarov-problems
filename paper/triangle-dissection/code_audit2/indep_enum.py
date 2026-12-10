"""Paper audit 2: independent exhaustive enumerator for F_unit(s,n) and F_bary(s,n) (no SAT, no code from code/).

Coordinates (different from code/): a point is (X, Y) meaning the Cartesian point (X/12, Y*sqrt(3)/12).
Lattice point i + j*omega -> (12i + 6j, 6j).  Delta_s = {Y >= 0, Y <= X, X + Y <= 12 s}.
Point group D6: R = rotation by 60 degrees (X,Y) -> ((X - 3Y)/2, (X + Y)/2), F = reflection (X,Y) -> (X,-Y).
G = {p -> R^k F^f p + t : t lattice vector}.  Units: 'bary' tiles (V, M, O) = (cell vertex, edge midpoint, centroid);
'unit' = cells (frozenset of 3 lattice points).

The search enumerates all pairs (S, F) with: S a set of units of Delta_s containing the anchor unit a0, F a set of
n elements of G containing the identity, and {g(S) : g in F} a partition of the units of Delta_s.  Each such pair is
reached by exactly one leaf (the first uncovered unit b is covered by exactly one (g, a) in F x S), so the count is
exact.  It also returns the set of distinct partitions (dissections) and the stabiliser orders of their pieces.
"""
import sys
import time
from itertools import product


def rot(p):
    X, Y = p
    assert (X - 3 * Y) % 2 == 0 and (X + Y) % 2 == 0
    return ((X - 3 * Y) // 2, (X + Y) // 2)


def refl(p):
    return (p[0], -p[1])


def h_apply(h, p):
    k, f = h
    if f:
        p = refl(p)
    for _ in range(k):
        p = rot(p)
    return p


H = [(k, f) for f in (0, 1) for k in range(6)]


def is_lattice(t):
    X, Y = t
    return Y % 6 == 0 and (X - Y) % 12 == 0


def g_apply(g, p):
    k, f, tx, ty = g
    q = h_apply((k, f), p)
    return (q[0] + tx, q[1] + ty)


def L(i, j):
    return (12 * i + 6 * j, 6 * j)


def in_delta(p, s):
    X, Y = p
    return Y >= 0 and Y <= X and X + Y <= 12 * s


def cells(s):
    out = []
    for i in range(-1, s + 1):
        for j in range(-1, s + 1):
            up = (L(i, j), L(i + 1, j), L(i, j + 1))
            dn = (L(i + 1, j), L(i, j + 1), L(i + 1, j + 1))
            for c in (up, dn):
                if all(in_delta(p, s) for p in c):
                    out.append(frozenset(c))
    return sorted(set(out), key=lambda c: sorted(c))


def mid(p, q):
    return ((p[0] + q[0]) // 2, (p[1] + q[1]) // 2)


def centroid(c):
    c = list(c)
    X = sum(p[0] for p in c)
    Y = sum(p[1] for p in c)
    assert X % 3 == 0 and Y % 3 == 0
    return (X // 3, Y // 3)


def tiles_of(c):
    O = centroid(c)
    out = []
    for V in c:
        for W in c:
            if W != V:
                out.append((V, mid(V, W), O))
    return out


def unit_apply(mode, g, u):
    if mode == "bary":
        return tuple(g_apply(g, p) for p in u)
    return frozenset(g_apply(g, p) for p in u)


def maps_between(mode, a, b):
    """all g in G with g(a) = b."""
    res = []
    if mode == "bary":
        V, M, O = a
        for h in H:
            hv = h_apply(h, V)
            t = (b[0][0] - hv[0], b[0][1] - hv[1])
            g = (h[0], h[1], t[0], t[1])
            if unit_apply(mode, g, a) == b:
                assert is_lattice(t)
                res.append(g)
        assert len(res) == 1, (a, b, res)
    else:
        a0 = min(a)
        for h in H:
            for v in b:
                hv = h_apply(h, a0)
                t = (v[0] - hv[0], v[1] - hv[1])
                g = (h[0], h[1], t[0], t[1])
                if is_lattice(t) and unit_apply(mode, g, a) == b:
                    res.append(g)
        res = sorted(set(res))
        assert len(res) == 6, (a, b, res)
    return res


class Instance:
    def __init__(self, s, n, mode, anchor="corner0"):
        self.s, self.n, self.mode = s, n, mode
        cs = cells(s)
        assert len(cs) == s * s
        if mode == "bary":
            units = [t for c in cs for t in tiles_of(c)]
        else:
            units = list(cs)
        assert len(set(units)) == len(units)

        def key(u):
            pts = list(u)
            X = sum(p[0] for p in pts)
            Y = sum(p[1] for p in pts)
            return (Y, X)
        units.sort(key=key)
        self.units = units
        self.index = {u: i for i, u in enumerate(units)}
        N = len(units)
        self.N = N
        assert N % n == 0
        self.k = N // n
        G = {}
        pre = [[] for _ in range(N)]   # pre[b] = list of (a, gi) with g(a) = b
        for ai, a in enumerate(units):
            for bi, b in enumerate(units):
                for g in maps_between(mode, a, b):
                    if g not in G:
                        G[g] = len(G)
                    pre[bi].append((ai, G[g]))
        self.G = list(G.keys())
        self.Gidx = G
        ident = (0, 0, 0, 0)
        self.id = G[ident]
        img = []
        for g in self.G:
            img.append([self.index.get(unit_apply(mode, g, u)) for u in units])
        self.img = img
        inv = []
        for gi in range(len(self.G)):
            iv = [None] * N
            for a in range(N):
                b = img[gi][a]
                if b is not None:
                    iv[b] = a
            inv.append(iv)
        self.inv = inv
        self.pre = pre
        if mode == "bary":
            if anchor == "corner0":
                a0 = (L(0, 0), mid(L(0, 0), L(1, 0)), centroid([L(0, 0), L(1, 0), L(0, 1)]))
            else:   # a corner tile at the top vertex s*omega, on the left edge
                top = L(0, s)
                a0 = (top, mid(top, L(0, s - 1)), centroid([L(0, s - 1), L(1, s - 1), top]))
        else:
            if anchor == "corner0":
                a0 = frozenset([L(0, 0), L(1, 0), L(0, 1)])
            else:
                a0 = frozenset([L(0, s - 1), L(1, s - 1), L(0, s)])
        self.a0 = self.index[a0]

    def enumerate(self, limit=None, time_limit=None, want_partitions=True):
        N, n, k = self.N, self.n, self.k
        img, inv, pre = self.img, self.inv, self.pre
        covered = [False] * N
        inS = [False] * N
        S = []
        F = []
        sols = [0]
        parts = {}
        t0 = time.time()
        stop = [False]

        def add_unit(a):
            marked = []
            for g in F:
                c = img[g][a]
                if c is None or covered[c]:
                    for m in marked:
                        covered[m] = False
                    return None
                covered[c] = True
                marked.append(c)
            inS[a] = True
            S.append(a)
            return marked

        def del_unit(a, marked):
            S.pop()
            inS[a] = False
            for m in marked:
                covered[m] = False

        def add_g(g):
            marked = []
            for a in S:
                c = img[g][a]
                if c is None or covered[c]:
                    for m in marked:
                        covered[m] = False
                    return None
                covered[c] = True
                marked.append(c)
            F.append(g)
            return marked

        def del_g(g, marked):
            F.pop()
            for m in marked:
                covered[m] = False

        def rec(start):
            if stop[0]:
                return
            b = start
            while b < N and covered[b]:
                b += 1
            if b == N:
                assert len(F) == n and len(S) == k
                sols[0] += 1
                if want_partitions:
                    key = frozenset(frozenset(img[g][a] for a in S) for g in F)
                    parts[key] = frozenset(S)
                if limit is not None and sols[0] >= limit:
                    stop[0] = True
                if time_limit is not None and time.time() - t0 > time_limit:
                    stop[0] = True
                return
            if time_limit is not None and time.time() - t0 > time_limit:
                stop[0] = True
                return
            # option 1: b = g(a) with g in F already, a new in S
            if len(S) < k:
                for g in list(F):
                    a = inv[g][b]
                    if a is None or inS[a]:
                        continue
                    mk = add_unit(a)
                    if mk is None:
                        continue
                    rec(b + 1)
                    del_unit(a, mk)
            # option 2: b = g(a) with g new
            if len(F) < n:
                Fset = set(F)
                for a, g in pre[b]:
                    if g in Fset:
                        continue
                    if inS[a]:
                        mk = add_g(g)
                        if mk is None:
                            continue
                        rec(b + 1)
                        del_g(g, mk)
                    elif len(S) < k:
                        mk1 = add_g(g)
                        if mk1 is None:
                            continue
                        mk2 = add_unit(a)
                        if mk2 is None:
                            del_g(g, mk1)
                            continue
                        rec(b + 1)
                        del_unit(a, mk2)
                        del_g(g, mk1)

        F.append(self.id)
        a0 = self.a0
        covered[a0] = True
        inS[a0] = True
        S.append(a0)
        rec(0)
        complete = not stop[0] or (limit is not None and sols[0] >= limit and False)
        return sols[0], parts, (not stop[0]), time.time() - t0

    def stab_order(self, piece):
        piece = frozenset(piece)
        cnt = 0
        for gi in range(len(self.G)):
            im = self.img[gi]
            ok = True
            for a in piece:
                c = im[a]
                if c is None or c not in piece:
                    ok = False
                    break
            if ok:
                cnt += 1
        return cnt


if __name__ == "__main__":
    s, n, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    anchor = sys.argv[4] if len(sys.argv) > 4 else "corner0"
    tl = float(sys.argv[5]) if len(sys.argv) > 5 else None
    I = Instance(s, n, mode, anchor)
    cnt, parts, complete, dt = I.enumerate(time_limit=tl)
    weighted = sum(I.stab_order(P) ** (n - 1) for P in parts.values())
    print("indep %s(s=%d,n=%d) anchor=%s |G'|=%d: (S,F) pairs=%d dissections=%d sum|Stab|^(n-1)=%d complete=%s %.1fs"
          % (mode, s, n, anchor, len(I.G), cnt, len(parts), weighted, complete, dt))
