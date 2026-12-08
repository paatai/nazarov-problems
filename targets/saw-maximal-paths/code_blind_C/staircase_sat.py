"""Find a Hamiltonian path of the m x m grid that agrees with the diagonal staircase packing on
R = [w, m-1-w]^2 (every site of R has exactly its two packing edges), by SAT with lazy subtour cuts.
Packing: site (x,y), c = x - y + p; c even -> joined to (x+1,y),(x,y-1); c odd -> (x-1,y),(x,y+1).
Model: extra vertex z adjacent to every site outside R; every vertex has degree exactly 2
(Hamiltonian cycle through z = Hamiltonian path of the grid with both ends outside R).
usage: python3 staircase_sat.py m w p [outfile]"""
import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def build(m, w, p):
    inR = lambda x, y: w <= x <= m-1-w and w <= y <= m-1-w
    pool = IDPool()
    edges = {}
    def ev(a, b):
        key = (min(a, b), max(a, b))
        if key not in edges: edges[key] = pool.id(('e',) + key)
        return edges[key]
    Z = (-1, -1)
    verts = [(x, y) for y in range(m) for x in range(m)]
    inc = {v: [] for v in verts}; inc[Z] = []
    for (x, y) in verts:
        for (dx, dy) in ((1, 0), (0, 1)):
            u = (x+dx, y+dy)
            if u[0] < m and u[1] < m:
                l = ev((x, y), u); inc[(x, y)].append(l); inc[u].append(l)
        if not inR(x, y):
            l = ev((x, y), Z); inc[(x, y)].append(l); inc[Z].append(l)
    clauses = []
    def pack_nbrs(x, y):
        c = (x - y + p) % 2
        return [(x+1, y), (x, y-1)] if c == 0 else [(x-1, y), (x, y+1)]
    for (x, y) in verts:
        if inR(x, y):
            nb = pack_nbrs(x, y)
            for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                u = (x+dx, y+dy)
                if 0 <= u[0] < m and 0 <= u[1] < m:
                    l = ev((x, y), u)
                    clauses.append([l] if u in nb else [-l])
    for v, lits in inc.items():
        enc = CardEnc.equals(lits=lits, bound=2, vpool=pool, encoding=EncType.totalizer)
        clauses.extend(enc.clauses)
    return pool, edges, clauses, verts, Z

def solve(m, w, p, maxiter=2000):
    pool, edges, clauses, verts, Z = build(m, w, p)
    S = Cadical153(bootstrap_with=clauses)
    inv = {l: k for k, l in edges.items()}
    for it in range(maxiter):
        if not S.solve():
            return None, it
        model = set(l for l in S.get_model() if l > 0)
        adj = {}
        for l in model:
            if l in inv:
                a, b = inv[l]; adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
        # components
        seen = set(); comps = []
        for v in list(adj):
            if v in seen: continue
            stack = [v]; comp = []; seen.add(v)
            while stack:
                u = stack.pop(); comp.append(u)
                for t in adj[u]:
                    if t not in seen: seen.add(t); stack.append(t)
            comps.append(comp)
        if len(comps) == 1:
            # extract path: cycle through Z
            cyc = [Z]; prev = None; cur = Z
            while True:
                nxt = [t for t in adj[cur] if t != prev]
                if not nxt: break
                n = nxt[0] if (prev is not None or len(nxt) == 1) else nxt[0]
                if n == Z: break
                cyc.append(n); prev, cur = cur, n
            path = cyc[1:]
            return path, it
        for comp in comps:
            cs = set(comp)
            cut = [l for (a, b), l in edges.items() if (a in cs) != (b in cs)]
            S.add_clause(cut)
    return 'maxiter', maxiter

if __name__ == '__main__':
    m, w, p = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    path, it = solve(m, w, p)
    if path is None:
        print(f"m={m} w={w} p={p}: UNSAT after {it} cut rounds")
    elif path == 'maxiter':
        print(f"m={m} w={w} p={p}: no answer after {it} rounds")
    else:
        assert len(path) == m*m and len(set(path)) == m*m
        assert all(abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1 for a, b in zip(path, path[1:]))
        print(f"m={m} w={w} p={p}: FOUND Hamiltonian path after {it} cut rounds; ends {path[0]} {path[-1]}")
        if len(sys.argv) > 4:
            with open(sys.argv[4], 'w') as f:
                for (x, y) in path: f.write(f"{x} {y}\n")
