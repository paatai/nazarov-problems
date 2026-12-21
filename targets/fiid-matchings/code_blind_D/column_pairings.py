"""Search for periodic perfect matchings P0 of the triangular lattice T (vertex set Z^2,
neighbours +-(1,0), +-(0,1), +-(1,1)) such that P0 and g.P0 differ only by finite cycles
(cycles whose lift to the plane closes up) for g in a set of generators of the symmetry
group acting on the column lattice (translations, rho_tri of order 3, rho_hex of order 6).

Works on the torus Z^2 / n Z^2.  A cycle of P Delta Q on the torus lifts to a finite cycle
in the plane iff the sum of its edge vectors (taken along the cycle) is 0.
Evidence/verification of a finite combinatorial fact only.
"""
import itertools, sys

DIRS = [(1, 0), (0, 1), (1, 1)]
RHO_TRI = ((0, -1), (1, -1))
RHO_HEX = ((1, -1), (1, 0))


def mat(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


class Torus:
    def __init__(self, n):
        self.n = n
        self.V = [(x, y) for x in range(n) for y in range(n)]
        self.idx = {v: i for i, v in enumerate(self.V)}

    def red(self, v):
        return (v[0] % self.n, v[1] % self.n)

    def edges(self):
        # an edge = (vertex, direction) with direction in DIRS, so each lattice edge once
        return [(v, d) for v in self.V for d in DIRS]


def edge_key(T, v, d):
    """canonical key of the edge from v in direction d (d may be negative)."""
    if d in DIRS:
        return (T.red(v), d)
    md = (-d[0], -d[1])
    assert md in DIRS, d
    return (T.red((v[0] + d[0], v[1] + d[1])), md)


def enumerate_pms(T, limit=None):
    order = T.V
    matched = {}
    res2 = []

    def rec2(cur):
        if limit and len(res2) >= limit:
            return
        v = None
        for u in order:
            if u not in matched:
                v = u
                break
        if v is None:
            res2.append(frozenset(cur))
            return
        for d in DIRS + [(-1, 0), (0, -1), (-1, -1)]:
            w = T.red((v[0] + d[0], v[1] + d[1]))
            if w == v or w in matched:
                continue
            matched[v] = w
            matched[w] = v
            cur.append(edge_key(T, v, d))
            rec2(cur)
            cur.pop()
            del matched[v]
            del matched[w]

    rec2([])
    return res2


def apply_affine(T, P, M, t):
    """image of the edge set P under x -> M x + t."""
    out = set()
    for (v, d) in P:
        a = mat(M, v)
        a = (a[0] + t[0], a[1] + t[1])
        dd = mat(M, d)
        out.add(edge_key(T, a, dd))
    return frozenset(out)


def cycle_windings(T, P, Q):
    """Decompose P Delta Q into cycles on the torus; return list of (length, winding vector)."""
    D = set(P) ^ set(Q)
    adj = {}
    for (v, d) in D:
        w = T.red((v[0] + d[0], v[1] + d[1]))
        adj.setdefault(v, []).append((w, d))
        adj.setdefault(w, []).append((v, (-d[0], -d[1])))
    seen_e = set()
    out = []
    for (v0, d0) in D:
        if (v0, d0) in seen_e:
            continue
        # walk the cycle
        length = 0
        wind = [0, 0]
        v, came = v0, None
        start_key = (v0, d0)
        cur_key = start_key
        cur_v = v0
        cur_d = d0
        while True:
            seen_e.add(edge_key(T, cur_v, cur_d))
            length += 1
            wind[0] += cur_d[0]
            wind[1] += cur_d[1]
            nxt = T.red((cur_v[0] + cur_d[0], cur_v[1] + cur_d[1]))
            # choose the other edge at nxt
            opts = [(w, d) for (w, d) in adj[nxt] if edge_key(T, nxt, d) != edge_key(T, cur_v, cur_d)]
            assert len(opts) == 1, (nxt, adj[nxt])
            w, d = opts[0]
            cur_v, cur_d = nxt, d
            if edge_key(T, cur_v, cur_d) == edge_key(T, v0, d0):
                break
        out.append((length, tuple(wind)))
    return out


def all_finite(T, P, Q):
    return all(w == (0, 0) for (_, w) in cycle_windings(T, P, Q))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    T = Torus(n)
    pms = enumerate_pms(T)
    print("n =", n, "number of perfect matchings on torus:", len(pms))
    I = ((1, 0), (0, 1))
    gens = {
        "tau_e1": (I, (1, 0)),
        "tau_e2": (I, (0, 1)),
        "rho_tri": (RHO_TRI, (0, 0)),
        "rho_hex": (RHO_HEX, (0, 0)),
    }
    good = []
    for P in pms:
        ok = {}
        for name, (M, t) in gens.items():
            ok[name] = all_finite(T, P, apply_affine(T, P, M, t))
        if ok["tau_e1"] and ok["tau_e2"] and ok["rho_tri"]:
            good.append((P, ok))
    print("PMs with finite differences for tau_e1, tau_e2, rho_tri:", len(good))
    print("  of which also rho_hex:", sum(1 for P, ok in good if ok["rho_hex"]))
    for P, ok in good[:5]:
        print(sorted(P), ok)
