# Paper audit 2, own code. Sections 6 and 7.
#  (a) Lemma 7.1 by brute force for L = 3, 5, 7, and a counterexample if chords are allowed.
#  (b) Section 6: the graph G for finite groups Q instead of F_2: |Aut(G)| = |Q|, degrees, chi(G) = max(chi(Cay), 3).
#  (c) Section 7: the graph G for finite groups Q: the families X that come from proper 3-colourings are
#      exactly the families with (A) and (B); with two copies {1,2} x Q -> Q there is no 3-colouring.
import itertools
import random
from pysat.solvers import Cadical153


def colourable(n, edges, k, extra=()):
    v = lambda x, c: x * k + c + 1
    with Cadical153() as s:
        for x in range(n):
            s.add_clause([v(x, c) for c in range(k)])
        for x, y in edges:
            for c in range(k):
                s.add_clause([-v(x, c), -v(y, c)])
        for x, c, sign in extra:
            s.add_clause([v(x, c) if sign else -v(x, c)])
        return s.solve()


# ---------- (a)
def lemma71():
    for L in (3, 5, 7):
        for out in itertools.product(range(3), repeat=L):
            ext = any(
                all(w[l] != w[(l + 1) % L] and w[l] != out[l] for l in range(L))
                for w in itertools.product(range(3), repeat=L)
            ) if L < 7 else None
            if L == 7:
                # transfer along the cycle
                ext = False
                for w0 in range(3):
                    if w0 == out[0]:
                        continue
                    cur = {w0}
                    for l in range(1, L):
                        cur = {c for c in range(3) if c != out[l] and any(c != d for d in cur)}
                    ext |= any(c != w0 for c in cur)
            assert ext == (len(set(out)) > 1), (L, out)
    # chords: K_5 contains the 5-cycle w1..w5, each w_l has one neighbour outside
    edges = list(itertools.combinations(range(5), 2)) + [(l, 5 + l) for l in range(5)]
    chord = colourable(10, edges, 3)
    print("Lemma 7.1: ok for L = 3, 5, 7; 5-cycle with chords (K_5) 3-colourable:", chord)


# ---------- finite groups as permutation groups
def generate(gens):
    n = len(gens[0])
    e = tuple(range(n))
    seen, todo = {e: 0}, [e]
    for x in todo:
        for g in gens:
            y = tuple(g[i] for i in x)  # x*g acts: first x then g
            if y not in seen:
                seen[y] = len(todo)
                todo.append(y)
    return todo, seen


def mulp(x, y):
    return tuple(y[i] for i in x)


def invp(x):
    r = [0] * len(x)
    for i, j in enumerate(x):
        r[j] = i
    return tuple(r)


def refine(adj, col):
    while True:
        sig = [(col[v], tuple(sorted(col[u] for u in adj[v]))) for v in range(len(adj))]
        ids = {s: i for i, s in enumerate(sorted(set(sig)))}
        new = [ids[s] for s in sig]
        if len(ids) == len(set(col)):
            return new
        col = new


def section6(gens, ss, name):
    """ss = [s_1..s_d], no involutions, pairwise s_i != s_j^{+-1}."""
    el, idx = generate(gens)
    e = el[0]
    d = len(ss)
    S = set(ss) | {invp(s) for s in ss}
    assert e not in S and len(S) == 2 * d
    assert len(generate(ss)[0]) == len(el)
    n = len(el)
    edges = {frozenset((idx[g], idx[mulp(g, s)])) for g in el for s in ss}
    cay = list(map(tuple, edges))
    N = n
    allE = list(cay)
    for g in el:
        for i, s in enumerate(ss, 1):
            xs = [idx[g]] + list(range(N, N + i + 1)) + [idx[mulp(g, s)]]
            N += i + 1
            allE += list(zip(xs, xs[1:]))
            allE.append((xs[1], N))
            N += 1
    adj = [[] for _ in range(N)]
    for x, y in allE:
        adj[x].append(y)
        adj[y].append(x)
    assert all(len(adj[v]) == 4 * d for v in range(n)) and max(len(adj[v]) for v in range(n, N)) == 3
    # individualize one old vertex; if the refinement is discrete, Aut acts freely on the orbit of it
    col = [0] * N
    col[0] = 1
    disc = len(set(refine(adj, col))) == N
    # old vertices are an Aut-invariant set (degree), Q acts transitively on it: |Aut| = |Q| iff stabilizer trivial
    k = next(k for k in range(1, 9) if colourable(n, cay, k))
    kG = next(k for k in range(1, 9) if colourable(N, allE, k))
    print(f"Section 6, {name}: |Q|={n}, d={d}, |V(G)|={N}, stabilizer trivial: {disc}, chi(Cay)={k}, chi(G)={kG}")
    assert disc and kG == max(k, 3)


# ---------- (c)
def build7(el, idx, T, S, copies, L=None):
    J = [(i, t) for i in range(copies) for t in range(len(T))]
    d = len(T)
    if L is None:
        L = d + 1 if (d + 1) % 2 else d + 2
        L = max(L, 3)
    assert L % 2 == 1 and L > d
    names = {}

    def V(*a):
        return names.setdefault(a, len(names))

    E = set()

    def edge(x, y):
        assert x != y
        E.add((min(x, y), max(x, y)))

    for g in range(len(el)):
        t, f, b = V("t", g), V("f", g), V("b", g)
        edge(t, f), edge(f, b), edge(t, b)
        for s in S:
            h = idx[mulp(el[g], s)]
            for u in "tfb":
                for v in "tfb":
                    if u != v:
                        edge(V(u, g), V(v, h))
        for (i, tau) in J:
            x, y = V("x", i, tau, g), V("y", i, tau, g)
            edge(x, y), edge(x, b), edge(y, b)
        for i in range(copies):
            w = [V("w", i, l, g) for l in range(L)]
            for l in range(L):
                edge(w[l], w[(l + 1) % L])
                edge(w[l], V("x", i, l, g) if l < d else f)
        for P in itertools.combinations(J, 2):
            z = [V("z", P, l, g) for l in range(3)]
            edge(z[0], z[1]), edge(z[1], z[2]), edge(z[0], z[2])
            for l, (i, tau) in enumerate(P):
                edge(z[l], V("y", i, tau, idx[mulp(el[g], invp(T[tau]))]))
            edge(z[2], f)
    return names, sorted(E), J


def section7(gens, Tw, Sgen, copies, name, brute):
    el, idx = generate(gens)
    S = set(Sgen) | {invp(s) for s in Sgen}
    assert el[0] not in S and len(generate(list(S))[0]) == len(el)
    names, E, J = build7(el, idx, Tw, S, copies)
    n = len(names)
    res = colourable(n, E, 3)
    # connectedness
    adj = [[] for _ in range(n)]
    for x, y in E:
        adj[x].append(y), adj[y].append(x)
    seen, st = {0}, [0]
    while st:
        for y in adj[st.pop()]:
            if y not in seen:
                seen.add(y), st.append(y)
    msg = f"Section 7, {name}, copies={copies}: |V|={n}, connected={len(seen) == n}, 3-colourable={res}"
    if brute:
        q = len(el)
        good = tot = 0
        fix = [(names["t", 0], 0, 1), (names["f", 0], 1, 1), (names["b", 0], 2, 1)]
        for X in itertools.product((0, 1), repeat=len(J) * q):
            val = {(i, t, g): X[(a * q) + g] for a, (i, t) in enumerate(J) for g in range(q)}
            condA = all(any(val[i, t, g] for t in range(len(Tw))) for i in range(copies) for g in range(q))
            condB = all(
                sum(val[i, t, idx[mulp(el[z], invp(Tw[t]))]] for i, t in J) <= 1 for z in range(q)
            )
            ext = colourable(n, E, 3, fix + [(names["x", i, t, g], 0, v) for (i, t, g), v in val.items()])
            assert ext == (condA and condB)
            good += ext
            tot += 1
        msg += f"; families X: {tot}, extend iff (A) and (B): True, good ones {good}"
        assert res == (good > 0)
    print(msg)
    return res


def cyc(n, k=1):
    return tuple((i + k) % n for i in range(n))


if __name__ == "__main__":
    lemma71()
    section6([cyc(13)], [cyc(13, 1), cyc(13, 3), cyc(13, 4)], "Z/13, {1,3,4}")
    section6([cyc(11)], [cyc(11, 1), cyc(11, 2), cyc(11, 3), cyc(11, 5)], "Z/11, {1,2,3,5}")
    a, b = (1, 2, 0, 3, 4), (0, 1, 3, 4, 2)  # 3-cycles, generate A_5
    ab = mulp(a, b)
    section6([a, b], [a, b, ab], "A_5, {a,b,ab}")
    section6([a, b], [ab, b, a, mulp(ab, ab)], "A_5, {ab,b,a,abab}")
    c, t = (1, 2, 3, 0), (1, 0, 2, 3)
    section6([c, t], [c, mulp(c, t), mulp(t, c)], "S_4, {c,ct,tc}")
    Z = lambda n, *k: [cyc(n, j) for j in k]
    assert section7(Z(3, 1), Z(3, 0, 1), Z(3, 1), 1, "Z/3, T={0,1}", True)
    assert section7(Z(4, 1), Z(4, 0, 1), Z(4, 1), 1, "Z/4, T={0,1}", True)
    assert section7(Z(3, 1), Z(3, 0, 1, 2), Z(3, 1), 1, "Z/3, T={0,1,2}", True)
    assert not section7(Z(3, 1), Z(3, 0, 1), Z(3, 1), 2, "Z/3, T={0,1}", True)
    assert not section7(Z(2, 1), Z(2, 0, 1), Z(2, 1), 2, "Z/2, T={0,1}", True)
    assert not section7(Z(5, 1), Z(5, 0, 1, 2), Z(5, 1), 2, "Z/5, T={0,1,2}", False)
    s3 = [(1, 2, 0), (1, 0, 2)]
    e3 = (0, 1, 2)
    assert section7(s3, [e3, s3[0], s3[1]], s3, 1, "S_3, T={1,r,s}", False)
    assert not section7(s3, [e3, s3[0], s3[1]], s3, 2, "S_3, T={1,r,s}", False)
    print("ALL OK")
