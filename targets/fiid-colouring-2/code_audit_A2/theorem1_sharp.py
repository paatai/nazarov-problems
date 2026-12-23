# Curated by Paata Ivanisvili
# Remarks on Theorem 1 of constructor_A2.md.
# (1) The range k <= 1+d/2 is optimal: if k-1 <= d < 2(k-1) there is a finite d-regular graph G with a proper k-colouring
#     such that any two colour classes induce a disjoint union of paths. (Lift G by a uniformly random covering map with a
#     uniformly random root: an Aut(T_d)-invariant proper k-colouring of T_d whose two-coloured components are finite.)
#     Construction: m=k-1 vertices in each class, j=d-(k-1). In class a the vertex number i has degree 2 towards the j colours
#     with (position of the colour) in {i,...,i+j-1} mod m and degree 1 towards the others. So for each pair (a,b) both
#     classes have j vertices of degree 2 and m-j >= 1 of degree 1: one path through all vertices of degree 2 with one end
#     in each class, and single edges for the rest.
# (2) The group must be unimodular: for d >= 4 colour a vertex of T_d by (level with respect to a fixed end + U) mod 3,
#     U uniform. The law is invariant under the stabilizer of the end, which is transitive, and every two-coloured
#     component is a star with d vertices. Here this is checked on a finite piece of the tree.
import itertools

def graph(d, k):
    m, j = k - 1, d - (k - 1)
    assert 0 <= j < m
    V = [(a, i) for a in range(k) for i in range(m)]
    others = {a: [b for b in range(k) if b != a] for a in range(k)}
    def two(v, b):
        a, i = v; return (others[a].index(b) - i) % m < j
    E = set()
    for a, b in itertools.combinations(range(k), 2):
        A2 = [(a, i) for i in range(m) if two((a, i), b)]; A1 = [(a, i) for i in range(m) if not two((a, i), b)]
        B2 = [(b, i) for i in range(m) if two((b, i), a)]; B1 = [(b, i) for i in range(m) if not two((b, i), a)]
        assert len(A2) == len(B2) == j and len(A1) == len(B1) == m - j
        path = [A1[0]]
        for x, y in zip(B2, A2): path += [x, y]
        path.append(B1[0])
        for u, v in zip(path, path[1:]):
            assert u[0] != v[0]; E.add(frozenset((u, v)))
        for u, v in zip(A1[1:], B1[1:]): E.add(frozenset((u, v)))
    return V, E

def largest_two_coloured_component(V, E, k):
    big = 0
    for a, b in itertools.combinations(range(k), 2):
        adj = {v: [] for v in V if v[0] in (a, b)}
        for e in E:
            u, v = tuple(e)
            if u in adj and v in adj: adj[u].append(v); adj[v].append(u)
        seen = set()
        for r in adj:
            if r in seen: continue
            comp, stack = {r}, [r]
            while stack:
                x = stack.pop()
                for y in adj[x]:
                    if y not in comp: comp.add(y); stack.append(y)
            edges = sum(len(adj[x]) for x in comp) // 2
            assert edges == len(comp) - 1, "cycle"            # every component is a tree
            seen |= comp; big = max(big, len(comp))
    return big

n = 0
for d in range(3, 21):
    for k in range(2, d + 2):
        if not (k - 1 <= d < 2 * (k - 1)): continue
        V, E = graph(d, k); deg = {v: 0 for v in V}
        for e in E:
            u, v = tuple(e); assert u[0] != v[0]; deg[u] += 1; deg[v] += 1
        assert all(x == d for x in deg.values()), (d, k)
        assert largest_two_coloured_component(V, E, k) <= 2 * (k - 1)
        n += 1
print(f"(1) construction verified for all {n} pairs with 3 <= d <= 20, 1+d/2 < k <= d+1")

for d in range(4, 12):
    # vertices: words; the root has level 0, one parent direction (towards the end) and d-1 children
    # finite piece: go up 6 levels from a base vertex and take all descendants to depth 6 of these
    H = 6; nodes = {(): 0}; edges = []; frontier = [()]
    for lev in range(1, H + 1 if d <= 6 else 5):
        new = []
        for x in frontier:
            for c in range(d - 1): y = x + (c,); nodes[y] = lev; edges.append((x, y)); new.append(y)
        frontier = new
    maxlev = max(nodes.values())
    for pair in itertools.combinations(range(3), 2):
        parent = {v: v for v in nodes}
        def find(v):
            while parent[v] != v: parent[v] = parent[parent[v]]; v = parent[v]
            return v
        for x, y in edges:
            if {nodes[x] % 3, nodes[y] % 3} == set(pair): parent[find(x)] = find(y)
        size = {}
        for v in nodes:
            if nodes[v] % 3 in pair: size[find(v)] = size.get(find(v), 0) + 1
        assert max(size.values()) == d
print("(2) colouring by level mod 3: the largest two-coloured component has d vertices, d = 4,...,11")
