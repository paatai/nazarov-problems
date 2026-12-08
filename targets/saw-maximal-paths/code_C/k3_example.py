"""Check of the explicit K=3 violation in constructor_C.md §5.2: list all internal linkages of {0,1,2}^2 with the given
crossing edges, and test which of them close a single path with the given outside structure."""
from itertools import combinations

sites = [(i, j) for i in range(3) for j in range(3)]
cross = {(0, 2): ['L'], (1, 2): ['U'], (2, 0): ['R'], (2, 1): ['R'], (2, 2): ['U', 'R']}
need = {v: 2 - len(cross.get(v, [])) for v in sites}
cand = [(a, b) for a in sites for b in sites if a < b and abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1]
ports = [(v, d) for v, ds in cross.items() for d in ds]
outside = {((2, 0), 'R'): ((2, 1), 'R'), ((2, 1), 'R'): ((2, 0), 'R'),
           ((1, 2), 'U'): ((2, 2), 'U'), ((2, 2), 'U'): ((1, 2), 'U')}
ends = [((0, 2), 'L'), ((2, 2), 'R')]

def linkages():
    for k in range(len(cand) + 1):
        for F in combinations(cand, k):
            deg = {v: 0 for v in sites}
            for a, b in F:
                deg[a] += 1; deg[b] += 1
            if deg != need:
                continue
            parent = {v: v for v in sites}
            def find(x):
                while parent[x] != x:
                    x = parent[x]
                return x
            ok = True
            for a, b in F:
                ra, rb = find(a), find(b)
                if ra == rb:
                    ok = False; break
                parent[ra] = rb
            if ok:
                yield F

def single_path(F):
    adj = {v: [] for v in sites}
    for a, b in F:
        adj[a].append(b); adj[b].append(a)
    def strand_end(p):
        v, d = p
        if len(cross[v]) == 2:
            return (v, [e for e in cross[v] if e != d][0])
        prev, cur = None, v
        while True:
            nxt = [w for w in adj[cur] if w != prev]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
        return (cur, cross[cur][0])
    cur, seen = ends[0], 0
    while True:
        q = strand_end(cur); seen += 2
        if q == ends[1]:
            return seen == len(ports)
        cur = outside[q]

Ls = list(linkages())
for F in Ls:
    print(sorted(F), "-> single path:", single_path(F))
print("number of internal linkages:", len(Ls), "; compatible:", sum(single_path(F) for F in Ls))
