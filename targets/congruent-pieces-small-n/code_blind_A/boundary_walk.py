# Curated by Paata Ivanisvili
# Boundary test (necessary condition for a dissection, for all n).
# The boundary of the triangle D is covered by sides of pieces.  Side j of the k-gon joins corners j and j+1.
# At a boundary vertex (inside a side of D) the corners have sum 180; the two extreme corners there have a side on
# the boundary.  At a corner of D the corners have sum 60; if there is only one corner there, both its sides lie on
# the boundary; otherwise the two extreme corners have one side each on the boundary.
# Hence going once around D gives a closed walk made of three segments (the sides of D):
#   start (s, j): corner s at a corner of D, side j of s along the side of D;
#   along side j to its other corner e; then either e is at the next corner of D (end of the segment), or e is an
#   extreme corner of a 180-type that contains another extreme corner s' (s' = e needs multiplicity 2), and we go on
#   from s' along one of its sides;
#   at a corner of D with a type of one corner e, the next segment starts at e along its other side; with a type of
#   several corners it starts at any corner s of the type (s = e needs multiplicity 2) along any side of s.
# If no such closed walk exists, the angle set with this cyclic order is impossible for all n.  The test is a finite
# reachability question; all walks of the dissection are included, so "impossible" is rigorous.
import itertools

SETS = {4: [(30, 90, 120, 120), (60, 60, 90, 150), (15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150),
            (60, 75, 90, 135), (20, 80, 120, 140), (40, 60, 100, 160), (60, 72, 96, 132)],
        5: [(30, 90, 120, 135, 165), (60, 90, 105, 135, 150)]}


def types(a, t):
    out = []

    def rec(i, rem, cur):
        if i == len(a):
            if rem == 0:
                out.append(tuple(cur))
            return
        c = 0
        while c * a[i] <= rem:
            rec(i + 1, rem - c * a[i], cur + [c])
            c += 1
    rec(0, t, [])
    return out


def orders(a):
    seen, out = set(), []
    for p in itertools.permutations(range(1, len(a))):
        o = tuple(a[i] for i in (0,) + p)
        r = (o[0],) + tuple(reversed(o[1:]))
        if min(o, r) not in seen:
            seen.add(min(o, r))
            out.append(o)
    return out


def possible(a):
    k = len(a)
    T1, T3 = types(a, 60), types(a, 180)
    sides = lambda i: ((i - 1) % k, i)
    other = lambda j, i: (j + 1) % k if j == i else j
    in1 = {e: [m for m in T1 if m[e] > 0] for e in range(k)}

    def nexts(e):
        r = set()
        for m in T3:
            if m[e]:
                for s in range(k):
                    if m[s] >= (2 if s == e else 1):
                        r |= {(s, j) for j in sides(s)}
        return r

    def reach(s, j):
        """all (e, jin) that can end the segment starting at corner s along side j"""
        seen, stack, ends = set(), [(s, j)], set()
        while stack:
            i, jj = stack.pop()
            if (i, jj) in seen:
                continue
            seen.add((i, jj))
            e = other(jj, i)
            if in1[e]:
                ends.add((e, jj))
            stack += list(nexts(e))
        return ends

    def links(e, jin):
        r = set()
        for m in in1[e]:
            if sum(m) == 1:
                r.add((e, [q for q in sides(e) if q != jin][0]))
            else:
                for s in range(k):
                    if m[s] >= (2 if s == e else 1):
                        r |= {(s, j) for j in sides(s)}
        return r

    starts = {(s, j) for m in T1 for s in range(k) if m[s] for j in sides(s)}
    step = {st: {n for e, jin in reach(*st) for n in links(e, jin)} for st in starts}
    for st in starts:
        lvl = {st}
        for _ in range(3):
            lvl = {n for x in lvl for n in step.get(x, set())}
        if st in lvl:
            return True, T1, T3
    return False, T1, T3


if __name__ == '__main__':
    for k, L in SETS.items():
        for S in L:
            for a in orders(S):
                p, T1, T3 = possible(a)
                print(a, 'not excluded' if p else 'IMPOSSIBLE for all n', '| corner types', T1, '| 180-types', T3)
