"""Square grid Z^2 (vertices (l,n), edges +-(1,0), +-(0,1)) with the Klein-bottle group
K = <a,b | a b a^-1 = b^-1> acting by a:(l,n)->(-l,n+1), b:(l,n)->(l+1,n).
Search for a periodic perfect matching P0 (period m Z x m Z) such that P0 Delta g.P0 consists
of finite cycles (zero winding on the torus) for g = a, b.  Evidence / finite verification.
"""
import sys

DIRS = [(1, 0), (0, 1)]


def run(m):
    V = [(x, y) for x in range(m) for y in range(m)]
    red = lambda v: (v[0] % m, v[1] % m)

    def key(v, d):
        if d in DIRS:
            return (red(v), d)
        return (red((v[0] + d[0], v[1] + d[1])), (-d[0], -d[1]))

    matched = {}
    res = []

    def rec(cur):
        v = next((u for u in V if u not in matched), None)
        if v is None:
            res.append(frozenset(cur))
            return
        for d in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            w = red((v[0] + d[0], v[1] + d[1]))
            if w == v or w in matched:
                continue
            matched[v] = w
            matched[w] = v
            cur.append(key(v, d))
            rec(cur)
            cur.pop()
            del matched[v]
            del matched[w]

    rec([])

    def img(P, f, fd):
        return frozenset(key(f(v), fd(d)) for (v, d) in P)

    fa = lambda v: (-v[0], v[1] + 1)
    fad = lambda d: (-d[0], d[1])
    fb = lambda v: (v[0] + 1, v[1])
    fbd = lambda d: d

    def windings(P, Q):
        D = set(P) ^ set(Q)
        adj = {}
        for (v, d) in D:
            w = red((v[0] + d[0], v[1] + d[1]))
            adj.setdefault(v, []).append((w, d))
            adj.setdefault(w, []).append((v, (-d[0], -d[1])))
        seen = set()
        out = []
        for e0 in D:
            if e0 in seen:
                continue
            v0, d0 = e0
            cv, cd = v0, d0
            wind = [0, 0]
            L = 0
            while True:
                seen.add(key(cv, cd))
                wind[0] += cd[0]
                wind[1] += cd[1]
                L += 1
                nx = red((cv[0] + cd[0], cv[1] + cd[1]))
                opts = [(w, d) for (w, d) in adj[nx] if key(nx, d) != key(cv, cd)]
                assert len(opts) == 1
                cv, cd = nx, opts[0][1]
                if key(cv, cd) == key(v0, d0):
                    break
            out.append((L, tuple(wind)))
        return out

    good = []
    for P in res:
        if all(w == (0, 0) for _, w in windings(P, img(P, fa, fad))) and \
           all(w == (0, 0) for _, w in windings(P, img(P, fb, fbd))):
            good.append(P)
    print("m =", m, "PMs:", len(res), "good for a,b:", len(good))
    for P in good[:3]:
        print(sorted(P))
        print("  a-cycles:", windings(P, img(P, fa, fad)))
        print("  b-cycles:", windings(P, img(P, fb, fbd)))
    # finite-difference graph: P ~ Q iff every cycle of P Delta Q has zero winding
    idx = {P: i for i, P in enumerate(res)}
    parent = list(range(len(res)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, P in enumerate(res):
        for j in range(i + 1, len(res)):
            Q = res[j]
            if all(w == (0, 0) for _, w in windings(P, Q)):
                parent[find(i)] = find(j)
    found = 0
    for P in res:
        ia, ib = idx[img(P, fa, fad)], idx[img(P, fb, fbd)]
        if find(idx[P]) == find(ia) == find(ib):
            found += 1
            if found <= 2:
                print("chain-connected to a.P and b.P:", sorted(P))
    comps = {}
    for i in range(len(res)):
        comps.setdefault(find(i), []).append(i)
    print("components:", sorted(len(c) for c in comps.values()), "; P with P~aP~bP:", found)
    return good


if __name__ == "__main__":
    for m in map(int, sys.argv[1:] or ["4"]):
        run(m)
