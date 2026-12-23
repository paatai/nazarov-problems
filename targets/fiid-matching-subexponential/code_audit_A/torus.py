# Curated by Paata Ivanisvili
# Hostile audit A of N196: finite quotients of the graphs of graphs.py, written in the format of ge.hpp (all neighbours inside).
import sys
import graphs as g


def quotient(G, red):
    o, nb = G; o = red(o); idx = {o: 0}; L = [o]; i = 0; adj = []
    while i < len(L):
        r = []
        for w in nb(L[i]):
            w = red(w)
            if w not in idx: idx[w] = len(L); L.append(w)
            r.append(idx[w])
        adj.append(r); i += 1
    return adj


def make(name, m):
    if name.startswith("Z, +-1,+-2"): return quotient(g.TWO_ENDED["Z, +-1,+-2"](), lambda v: (v[0] % m,))
    if name.startswith("Z x Z/3"): return quotient(g.TWO_ENDED["Z x Z/3"](), lambda v: ((v[0][0] % m,), v[1]))
    G = g.GRAPHS[name]()
    if name.startswith("Z^2 x Z/3, (1,0,1)"):
        return quotient(G, lambda v: (v[0] % m, v[1] % m, v[2]))
    if name in ("Z^2 x Z/3 (triangle fibres)", "Z^2 x K_5", "Z^2 x C_5", "Z^2 x C_7", "Z^2 x C_9", "Z^2 x Petersen", "Z^2[K_3]", "triangular[3K_1]"):
        return quotient(G, lambda v: ((v[0][0] % m, v[0][1] % m), v[1]))
    if name in ("triangular lattice", "king's graph", "Z^2, (1,0),(2,0),(0,1)", "Z^2, (1,0),(0,1),(4,0)", "Z^3, e1,e2,e3,e1+e2", "square lattice (bipartite control)"):
        return quotient(G, lambda v: tuple(x % m for x in v))
    if name in ("p3, <r,t>: triangles plus lines", "p4, <r,t>", "snub square 3.3.4.3.4 (p4)"):
        return quotient(G, lambda v: (v[0] % m, v[1] % m, v[2]))
    if name.startswith("Heisenberg"):
        return quotient(G, lambda v: tuple(x % m for x in v))
    if name.startswith("tricosm"):                       # m odd or even, t-direction modulo 3m'
        k = 3 * (m // 3 + 1)
        return quotient(G, lambda v: (v[0] % m, v[1] % m, v[2] % k))
    if name.startswith("kagome"):
        hexn = lambda v: [(v[0] % m, v[1] % m, 1 - v[2]), ((v[0] + (1 if v[2] else -1)) % m, v[1] % m, 1 - v[2]), (v[0] % m, (v[1] + (1 if v[2] else -1)) % m, 1 - v[2])]
        return quotient(g.line_graph(((0, 0, 0), hexn)), lambda v: v)
    if name == "L(square lattice)":
        sq = lambda v: [((v[0] + 1) % m, v[1]), ((v[0] - 1) % m, v[1]), (v[0], (v[1] + 1) % m), (v[0], (v[1] - 1) % m)]
        return quotient(g.line_graph(((0, 0), sq)), lambda v: v)
    if name.startswith("3.12.12"):
        return quotient(G, lambda x: ((x[0][0] % m, x[0][1] % m, x[0][2]), x[1]))
    raise SystemExit("no quotient for " + name)


if __name__ == "__main__":
    adj = make(sys.argv[1], int(sys.argv[2])); d = len(adj[0])
    assert all(len(set(r)) == d and i not in r for i, r in enumerate(adj)) and all(i in adj[j] for i, r in enumerate(adj) for j in r)
    with open(sys.argv[3], "w") as f:
        f.write(f"{len(adj)} {d}\n"); [f.write("0 " + " ".join(map(str, r)) + "\n") for r in adj]
    print(len(adj), d)
