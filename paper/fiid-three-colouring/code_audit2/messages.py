"""Exact comparison on finite trees: the greedy rule of Section 1.4 (event driven) against the messages (2.3), (2.11).

For balls in T_d with random times and orders the script computes the messages from the leaves (vertices outside the ball are
never coloured) and the colour (2.11) of every vertex, and runs the rule itself.  It asserts that time and colour agree at every
vertex, that the colouring is proper, that no vertex ever sees k colours while uncoloured, and that it is equivariant under a
random automorphism of the ball.  It also checks (R1)-(R3) on random sets of signals.
"""
import random
from itertools import permutations


def Psi(U, pi, E, k):
    """E: list of (time, colour) with different times"""
    seen, tE = set(), None
    for t, c in sorted(E):
        seen.add(c)
        if len(seen) >= k - 1:
            tE = t; break
    if tE is None or U < tE:
        N = {c for t, c in E if t <= U}
        return U, next(c for c in pi if c not in N)
    N = {c for t, c in E if t <= tE}
    left = [c for c in range(k) if c not in N]
    assert len(left) == 1
    return tE, left[0]


def ball(d, R):
    nb, lev = [[]], [0]
    v = 0
    while v < len(nb):
        if lev[v] < R:
            for _ in range(d if v == 0 else d - 1):
                nb.append([v]); lev.append(lev[v] + 1); nb[v].append(len(nb) - 1)
        v += 1
    return nb, lev


def greedy(nb, U, pi, k):
    n = len(nb); col, tau, chain = [None] * n, [None] * n, 0
    for v in sorted(range(n), key=lambda v: U[v]):
        if col[v] is not None: continue
        N = {col[w] for w in nb[v]} - {None}
        assert len(N) <= k - 2
        col[v] = next(c for c in pi[v] if c not in N); tau[v] = U[v]
        q = [v]
        for a in q:
            for w in nb[a]:
                if col[w] is None:
                    N = {col[x] for x in nb[w]} - {None}
                    assert len(N) <= k - 1                       # never k colours: no conflict
                    if len(N) == k - 1:
                        col[w] = next(c for c in range(k) if c not in N); tau[w] = U[v]; q.append(w)
        chain = max(chain, len(q))
    return col, tau, chain


def messages(nb, U, pi, k):
    """Z[(u,v)] for all directed edges, by recursion away from u; then (2.11)"""
    Z = {}

    def z(u, v):
        st = [(u, v, False)]
        while st:
            a, b, done = st.pop()
            if (a, b) in Z: continue
            ch = [w for w in nb[b] if w != a]
            if done or all((b, w) in Z for w in ch):
                Z[(a, b)] = Psi(U[b], pi[b], [Z[(b, w)] for w in ch], k)
            else:
                st.append((a, b, True)); st += [(b, w, False) for w in ch]
        return Z[(u, v)]
    return [Psi(U[v], pi[v], [z(v, w) for w in nb[v]], k) for v in range(len(nb))], Z


random.seed(5)
tot, mxc = 0, 0
for d, k, R, rep in ((4, 3, 6, 12), (3, 3, 8, 8), (5, 3, 5, 12), (5, 4, 5, 8), (6, 4, 4, 12), (7, 4, 4, 6), (9, 5, 3, 10), (4, 5, 5, 6)):
    nb, lev = ball(d, R); n = len(nb)
    for _ in range(rep):
        U = [random.random() for _ in range(n)]; pi = [random.sample(range(k), k) for _ in range(n)]
        col, tau, chain = greedy(nb, U, pi, k); mxc = max(mxc, chain)
        phi, Z = messages(nb, U, pi, k)
        assert all(phi[v] == (tau[v], col[v]) for v in range(n))
        assert all(col[v] != col[w] for v in range(n) for w in nb[v])
        for v in range(n):                                       # the dichotomy used in the proof of Theorem 1.1
            for w in nb[v]:
                a, b = Z[(v, w)], Z[(w, v)]
                assert a[0] != b[0]
                if a[0] < b[0]: assert phi[w] == a and phi[v][0] >= a[0] and phi[v][1] != a[1]
        # random automorphism: permute the children of every vertex
        g = [None] * n; g[0] = 0; st = [0]
        kids = lambda v: [w for w in nb[v] if lev[w] > lev[v]]
        while st:
            v = st.pop(); a, b = kids(v), kids(g[v]); random.shuffle(b)
            for x, y in zip(a, b): g[x] = y; st.append(x)
        inv = [0] * n
        for x in range(n): inv[g[x]] = x
        col2, _, _ = greedy(nb, [U[inv[v]] for v in range(n)], [pi[inv[v]] for v in range(n)], k)
        assert all(col2[v] == col[inv[v]] for v in range(n))
        tot += n
print(f'rule = messages, proper, no conflict, equivariant: {tot} vertices checked, longest chain {mxc}')
for _ in range(20000):
    k = random.choice((3, 4, 5)); m = random.randint(0, 7)
    E = [(random.random(), random.randrange(k)) for _ in range(m)]; U = random.random(); pi = random.sample(range(k), k)
    s = Psi(U, pi, E, k)
    assert s[0] <= U and s[1] not in {c for t, c in E if t <= s[0]}                       # (R1)
    t = random.random(); E2 = [e for e in E if e[0] <= t] + [(random.uniform(t, 1), random.randrange(k)) for _ in range(random.randint(0, 3))]
    s2 = Psi(U, pi, E2, k)
    if s[0] <= t or s2[0] <= t: assert s == s2                                           # (R2)
    r = random.sample(range(k), k)
    assert Psi(U, [r[c] for c in pi], [(x, r[c]) for x, c in E], k) == (s[0], r[s[1]])   # (R3)
print('(R1)-(R3): 20000 random cases ok')
