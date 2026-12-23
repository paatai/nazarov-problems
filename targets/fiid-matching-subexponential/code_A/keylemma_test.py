# Curated by Paata Ivanisvili
# Sanity test (not part of the proof) of Lemma 4 of constructor_A.md:
# in a finite induced subgraph G[C], for a maximum matching M and an unmatched vertex u far from the complement of C,
# the Gallai-Edmonds component K_u of u contains every vertex far from the complement (in the same deep component);
# in particular at most one unmatched vertex lies deep inside.
# Graphs: non-bipartite one-ended Cayley graphs (Z^2 with two generating sets, kagome lattice = Cayley graph of the wallpaper
# group p3 with two generators of order 3) and, as a control, the bipartite square lattice, where the lemma must fail.
import random, sys
import networkx as nx

def z2(gens, n):
    G = nx.Graph(); V = [(i, j) for i in range(n) for j in range(n)]; S = set(V)
    G.add_nodes_from(V)
    for (i, j) in V:
        for (a, b) in gens:
            if (i + a, j + b) in S: G.add_edge((i, j), (i + a, j + b))
    return G, {(i, j): min(i, j, n - 1 - i, n - 1 - j) for (i, j) in V}

def kagome(n):
    # edge midpoints of the triangular lattice: vertex (i,j,k), k = 0,1,2
    G = nx.Graph(); S = set((i, j, k) for i in range(n) for j in range(n) for k in range(3)); G.add_nodes_from(S)
    def add(u, v):
        if u in S and v in S: G.add_edge(u, v)
    for i in range(n):
        for j in range(n):
            a, b, c = (i, j, 0), (i, j, 1), (i, j, 2)
            add(a, b); add(b, c); add(a, c)                       # up triangle
            add(a, (i - 1, j, 1)); add(a, (i, j - 1, 2)); add(b, (i + 1, j - 1, 2))   # down triangles
    return G, {(i, j, k): min(i, j, n - 1 - i, n - 1 - j) for (i, j, k) in S}

def matching_number(G):
    return len(nx.max_weight_matching(G, maxcardinality=True))

def D_set(G):
    """vertices missed by some maximum matching: v in D iff nu(G-v) = nu(G); computed by even-reachability via deletion"""
    nu = matching_number(G); D = set()
    for v in G.nodes:
        H = G.copy(); H.remove_node(v)
        if matching_number(H) == nu: D.add(v)
    return D

def run(name, G0, depth, trials, frac, deep, seed):
    random.seed(seed); bad = 0; maxdeep = 0; nonempty = 0
    for _ in range(trials):
        G = G0.copy()
        for v in list(G.nodes):                                  # random holes near the boundary only
            if depth[v] <= 1 and random.random() < frac: G.remove_node(v)
        core = [v for v in G.nodes if depth[v] >= deep]
        if len(core) == 0: continue
        D = D_set(G)
        comp = list(nx.connected_components(G.subgraph(D)))
        inD = [v for v in core if v in D]
        if inD:
            nonempty += 1
            same = [c for c in comp if inD[0] in c][0]
            if not all(v in same for v in core): bad += 1
        M = nx.max_weight_matching(G, maxcardinality=True); cov = set(x for e in M for x in e)
        maxdeep = max(maxdeep, sum(1 for v in core if v not in cov))
    print(f"{name:34s} |V|={G0.number_of_nodes():4d} trials {trials}: core meets D in {nonempty}, violations {bad}, max #deep unmatched {maxdeep}")

if __name__ == "__main__":
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    G, dep = z2([(1, 0), (0, 1), (1, 1)], 12);            run("Z^2, triangular lattice", G, dep, T, 0.35, 4, 1)
    G, dep = z2([(1, 0), (2, 0), (0, 1)], 12);            run("Z^2, generators (1,0),(2,0),(0,1)", G, dep, T, 0.35, 4, 2)
    G, dep = kagome(8);                                    run("kagome lattice (group p3)", G, dep, T, 0.35, 3, 3)
    G, dep = z2([(1, 0), (0, 1)], 12);                     run("control: square lattice, bipartite", G, dep, T, 0.35, 4, 4)
