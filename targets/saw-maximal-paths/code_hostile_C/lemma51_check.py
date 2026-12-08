"""Hostile audit C. Check Lemma 5.1 of constructor_C.md exactly as written: in the boustrophedon of {0..m-1}^2 (row j left to
right iff j even), for r even, r+2 <= m-1, 1 <= x <= m-4, remove the 4 listed edges of B = {x,x+1,x+2} x {r,r+1,r+2} and add
the 4 listed edges; for odd r use the mirror image x -> m-1-x. Check that the result is a Hamiltonian path with the same
endpoints and that the difference lies in E_B; check the count floor((m-2)/3)*floor(m/3) of the disjoint family
x in {1,4,7,...}, r in {0,3,6,...}."""

def bous(m):
    return [(x, y) for y in range(m) for x in (range(m) if y % 2 == 0 else range(m - 1, -1, -1))]

def edges(p):
    return {frozenset((p[i], p[i + 1])) for i in range(len(p) - 1)}

def is_ham_path(E, sites, a, b):
    adj = {v: [] for v in sites}
    for e in E:
        u, v = tuple(e)
        if u not in adj or v not in adj: return False
        adj[u].append(v); adj[v].append(u)
    if any(len(adj[v]) > 2 for v in sites) or len(adj[a]) != 1 or len(adj[b]) != 1: return False
    prev, cur, seen = None, a, 1
    while cur != b:
        nxt = [w for w in adj[cur] if w != prev]
        if len(nxt) != 1: return False
        prev, cur = cur, nxt[0]; seen += 1
    return seen == len(sites)

def move(m, x, r):
    f = (lambda v: v) if r % 2 == 0 else (lambda v: (m - 1 - v[0], v[1]))
    rem = [((x, r), (x + 1, r)), ((x, r + 1), (x + 1, r + 1)), ((x + 1, r + 1), (x + 2, r + 1)), ((x + 1, r + 2), (x + 2, r + 2))]
    add = [((x, r), (x, r + 1)), ((x + 1, r), (x + 1, r + 1)), ((x + 1, r + 1), (x + 1, r + 2)), ((x + 2, r + 1), (x + 2, r + 2))]
    return [frozenset(map(f, e)) for e in rem], [frozenset(map(f, e)) for e in add], f

if __name__ == "__main__":
    for m in range(5, 16):
        p = bous(m); E = edges(p); sites = set(p); ok = 0; tot = 0; fam = 0
        for r in range(0, m - 2):
            for x in range(1, m - 3):
                rem, add, f = move(m, x, r); tot += 1
                B = {f((x + i, r + j)) for i in range(3) for j in range(3)}
                if all(e in E for e in rem) and not any(e in E for e in add):
                    E2 = (E - set(rem)) | set(add)
                    D = E ^ E2
                    if is_ham_path(E2, sites, p[0], p[-1]) and D and all(all(v in B for v in e) for e in D):
                        ok += 1
                        if x % 3 == 1 and r % 3 == 0: fam += 1
        print(f"m={m}: windows (r in [0,m-3], 1<=x<=m-4) {tot}, valid moves {ok}, disjoint family {fam}, "
              f"formula floor((m-2)/3)*floor(m/3) = {((m - 2) // 3) * (m // 3)}")
