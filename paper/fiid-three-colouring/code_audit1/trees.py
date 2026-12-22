# Curated by Paata Ivanisvili
# Paper audit 1: brute-force test on finite trees of the deterministic part of Section 2.
#  1. the colouring phi defined by (2.10) from the messages (2.9) is proper;
#  2. phi and the times tau_v are those of the rule of Section 1.4 run on the finite tree (sequential, with forced colourings);
#  3. Z(u,v) is the time and colour of v when u is never coloured (the interpretation after (2.4));
#  4. (R2) and (R3) on random signal sets.
import random
random.seed(7)

def Psi(U, pi, E, k):
    seen = set(); tE = None
    for (t, c) in sorted(E):
        seen.add(c)
        if len(seen) >= k - 1: tE = t; break
    if tE is None or U < tE:
        N = {c for (t, c) in E if t <= U}
        return (U, next(c for c in pi if c not in N))
    return (tE, next(c for c in range(k) if c not in seen))

def rule(adj, U, pi, k, banned=None):
    """sequential rule; `banned` is a vertex that is never coloured"""
    n = len(adj); col = [None] * n; tim = [None] * n
    for v in sorted(range(n), key=lambda v: U[v]):
        if v == banned or col[v] is not None: continue
        N = {col[w] for w in adj[v] if col[w] is not None}
        assert len(N) <= k - 2
        col[v] = next(c for c in pi[v] if c not in N); tim[v] = U[v]; stack = [v]
        while stack:
            x = stack.pop()
            for w in adj[x]:
                if col[w] is None and w != banned:
                    N = {col[z] for z in adj[w] if col[z] is not None}; assert len(N) <= k - 1, "conflict"
                    if len(N) == k - 1: col[w] = next(c for c in range(k) if c not in N); tim[w] = U[v]; stack.append(w)
    return col, tim

trees = 0
for trial in range(6000):
    k = random.choice([3, 3, 3, 4, 5]); dmax = random.choice([3, 4, 5, 6]); n = random.randint(2, 45)
    adj = [[]]
    for v in range(1, n):
        u = random.choice([w for w in range(v) if len(adj[w]) < dmax]); adj.append([u]); adj[u].append(v)
    U = [random.random() for _ in range(n)]; pi = [random.sample(range(k), k) for _ in range(n)]
    memo = {}
    def Z(u, v):
        if (u, v) not in memo: memo[(u, v)] = Psi(U[v], pi[v], [Z(v, w) for w in adj[v] if w != u], k)
        return memo[(u, v)]
    phi = [Psi(U[v], pi[v], [Z(v, w) for w in adj[v]], k) for v in range(n)]
    assert all(phi[v][1] != phi[w][1] for v in range(n) for w in adj[v])
    col, tim = rule(adj, U, pi, k)
    assert [p[1] for p in phi] == col and [p[0] for p in phi] == tim
    u = random.randrange(n)
    if adj[u]:
        c2, t2 = rule(adj, U, pi, k, banned=u); v = random.choice(adj[u]); assert Z(u, v) == (t2[v], c2[v])
    trees += 1
r2 = 0
for _ in range(200000):
    k = random.choice([3, 4, 5]); E = [(random.random(), random.randrange(k)) for _ in range(random.randint(0, 7))]; t = random.random(); U = random.random()
    E2 = [e for e in E if e[0] <= t] + [(random.uniform(t, 1), random.randrange(k)) for _ in range(random.randint(0, 5))]; pi = random.sample(range(k), k)
    a, b = Psi(U, pi, E, k), Psi(U, pi, E2, k)
    assert not (min(a[0], b[0]) <= t) or a == b
    rho = random.sample(range(k), k); c = Psi(U, [rho[x] for x in pi], [(s, rho[x]) for (s, x) in E], k); assert c == (a[0], rho[a[1]])
    assert a[1] not in {x for (s, x) in E if s <= a[0]} and a[0] <= U; r2 += 1
print(f"{trees} random trees: phi proper, equal to the sequential rule, messages = rule with u never coloured; {r2} random tests of (R1)-(R3): no exception")
