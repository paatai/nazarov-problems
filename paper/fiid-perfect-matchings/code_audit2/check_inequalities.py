# Curated by Paata Ivanisvili
"""Tests for Sections 4 and 6 of paper/fiid-perfect-matchings/main.tex.

(1) Theorem A(b), the polytope of k-matchings: for small random graphs the maximum of
    random linear functions over the inequalities of the paper is compared with the
    maximum over all k-matchings.  Control: without the inequalities with I nonempty
    the LP value is too large in some cases.
(2) The identity 2z(E(A)) + 2z(I) = k|A| + |I| - Psi_{A,I}(z) and the parity (6.2).
(3) The functions z of Propositions 4.1 and 6.1 on a torus of the triangular lattice
    (d = 6, odd cycles of length 3), for random (k-)matchings with a few deficient
    points: vertex sums, and the inequalities (ii).  For k = 1 the minimum of z(dA) over
    ALL odd sets of the torus is computed with a Gomory-Hu tree.  For k = 2, 3 the
    minimum over all I is computed for every connected A with at most 6 points in a
    sample of places.  R is of moderate size here, much smaller than in the proof.
(4) Remark 10.2: Cay(Z,{+-1,+-2}), an interval A with one unmatched point in the middle
    and no edge of M in dA.  z(dA) is about 6*delta/4 if M has no other unmatched point,
    but about 6/4 if there are unmatched points next to the ends of A.
"""
import itertools, random
import numpy as np
import networkx as nx
from scipy.optimize import linprog

random.seed(5); rng = np.random.default_rng(5)


def test_polytope(trials=60):
    worst, count, control = 0.0, 0, 0
    for _ in range(trials):
        n = random.randint(4, 6); k = random.randint(1, 3)
        H = nx.gnp_random_graph(n, 0.75, seed=random.randrange(10 ** 9))
        E = [tuple(sorted(e)) for e in H.edges()]
        if not 3 <= len(E) <= 13:
            continue
        kms = [F for r in range(len(E) + 1) for F in itertools.combinations(range(len(E)), r)
               if all(sum(v in E[i] for i in F) <= k for v in range(n))]
        A_ub, b_ub, A0, b0 = [], [], [], []
        for v in range(n):
            A_ub.append([1.0 if v in e else 0.0 for e in E]); b_ub.append(k)
            A0.append(A_ub[-1]); b0.append(k)
        for r in range(n + 1):
            for A in itertools.combinations(range(n), r):
                A = set(A)
                inn = [2.0 if e[0] in A and e[1] in A else 0.0 for e in E]
                bd = [i for i, e in enumerate(E) if (e[0] in A) != (e[1] in A)]
                for q in range(len(bd) + 1):
                    if (k * len(A) + q) % 2 == 0:
                        continue
                    for I in itertools.combinations(bd, q):
                        row = list(inn)
                        for i in I:
                            row[i] += 2.0
                        A_ub.append(row); b_ub.append(k * len(A) + q - 1)
                        if q == 0:
                            A0.append(row); b0.append(b_ub[-1])
        for _ in range(12):
            c = rng.normal(size=len(E)) + 0.3
            lp = -linprog(-c, A_ub=np.array(A_ub), b_ub=np.array(b_ub), bounds=[(0, 1)] * len(E),
                          method="highs").fun
            bf = max(sum(c[i] for i in F) for F in kms)
            worst = max(worst, abs(lp - bf)); count += 1
            lp0 = -linprog(-c, A_ub=np.array(A0), b_ub=np.array(b0), bounds=[(0, 1)] * len(E),
                           method="highs").fun
            control += lp0 > bf + 1e-6
    print("(1) %d linear functions: largest |LP value - best k-matching| = %.2e; "
          "without the inequalities with I nonempty the LP value is too large %d times"
          % (count, worst, control))
    assert count > 300 and control > 0
    assert worst < 1e-7


def psi(z, bd, I):
    return sum(1 - z[e] if e in I else z[e] for e in bd)


def test_identities(trials=400):
    worst = 0.0
    for _ in range(trials):
        n = random.randint(5, 9)
        H = nx.gnp_random_graph(n, 0.6, seed=random.randrange(10 ** 9))
        E = [tuple(sorted(e)) for e in H.edges()]
        z = {e: random.random() for e in E}
        A = set(random.sample(range(n), random.randint(1, n)))
        bd = [e for e in E if (e[0] in A) != (e[1] in A)]
        I = {e for e in bd if random.random() < .5}
        inn = sum(z[e] for e in E if e[0] in A and e[1] in A)
        s = sum(z[e] for v in A for e in E if v in e)          # in place of k|A|
        worst = max(worst, abs(2 * inn + 2 * sum(z[e] for e in I) - (s + len(I) - psi(z, bd, I))))
        F = {e: float(random.random() < .5) for e in E}
        s = sum(F[e] for v in A for e in E if v in e)
        assert (round(psi(F, bd, I)) - (s + len(I))) % 2 == 0
    print("(2) largest defect of the identity: %.2e; the parity (6.2) holds" % worst)


def torus(N):
    G = nx.Graph()
    for x in range(N):
        for y in range(N):
            for a, b in ((1, 0), (0, 1), (1, 1)):
                G.add_edge((x, y), ((x + a) % N, (y + b) % N))
    return G


def key(u, v):
    return (u, v) if u < v else (v, u)


def k_matching(G, k, holes):
    """random k-matching that is deficient exactly near the prescribed holes"""
    H = G.copy()
    F = set()
    deg = dict.fromkeys(G, 0)
    for r in range(k):
        W = H.copy(); W.remove_nodes_from(holes if r == 0 else [])
        for u, v in W.edges():
            W[u][v]["weight"] = 1 + 0.5 * random.random()
        for u, v in nx.max_weight_matching(W, maxcardinality=True):
            F.add(key(u, v)); H.remove_edge(u, v); deg[u] += 1; deg[v] += 1
    return F, {v for v in G if deg[v] < k}


def build_z(G, N, k, F, U, delta, R):
    d = 6
    dist = nx.multi_source_dijkstra_path_length(G, U) if U else dict.fromkeys(G, 10 ** 9)
    t = {key(u, v): max(delta, 1 - min(dist[u], dist[v]) / R) for u, v in G.edges()}
    z = {e: (1 - t[e]) * (e in F) + t[e] * k / d for e in t}
    eta = {v: k - sum(z[key(v, w)] for w in G[v]) for v in G}
    for (x, y), h in eta.items():
        p, q = ((x + 1) % N, y), ((x + 1) % N, (y + 1) % N)      # triangle x p q
        z[key((x, y), p)] += h / 2; z[key(p, q)] -= h / 2; z[key((x, y), q)] += h / 2
    return z, eta


def min_odd_cut(G, z):
    H = nx.Graph()
    for (u, v), w in z.items():
        H.add_edge(u, v, capacity=w)
    T = nx.gomory_hu_tree(H)
    best = 9.0
    for u, v, w in list(T.edges(data="weight")):
        T.remove_edge(u, v)
        if len(nx.node_connected_component(T, u)) % 2:
            best = min(best, w)
        T.add_edge(u, v, weight=w)
    return best


def connected_sets(G, o, m):
    out, layer = set(), {frozenset([o])}
    while layer:
        out |= layer
        layer = {A | {w} for A in layer if len(A) < m for v in A for w in G[v] if w not in A}
    return out


def min_psi(G, z, k, A):
    bd = [z[key(v, w)] for v in A for w in G[v] if w not in A]
    val = sum(min(a, 1 - a) for a in bd); q = sum(a > .5 for a in bd)
    if (k * len(A) + q) % 2 == 0:
        if not bd:
            return 9.0
        val += min(abs(1 - 2 * a) for a in bd)
    return val


def test_z():
    N = 16
    G = torus(N)
    print("(3) torus %d x %d of the triangular lattice, d = 6" % (N, N))
    for delta, R in ((0.35, 8), (0.25, 10)):
        for holes in ([(0, 0), (7, 8)], [(3, 3), (4, 3)], [(0, 0), (1, 5), (8, 8), (12, 3)]):
            F, U = k_matching(G, 1, holes)
            z, eta = build_z(G, N, 1, F, U, delta, R)
            s = max(abs(sum(z[key(v, w)] for w in G[v]) - 1) for v in G)
            print("  k=1 delta=%.2f R=%2d |U|=%d: max|eta|*R=%.2f, vertex sums off by %.0e, "
                  "min z=%.3f, min over all odd cuts z(dA)=%.6f"
                  % (delta, R, len(U), max(map(abs, eta.values())) * R, s, min(z.values()), min_odd_cut(G, z)))
    for k in (2, 3):
        for delta, R in ((0.35, 8), (0.25, 10)):
            for holes in ([(0, 0), (7, 8)], [(3, 3), (4, 3)]):
                F, U = k_matching(G, k, holes)
                z, eta = build_z(G, N, k, F, U, delta, R)
                s = max(abs(sum(z[key(v, w)] for w in G[v]) - k) for v in G)
                places = random.sample(sorted(G), 6) + sorted(U)[:2]
                m1 = min(min_psi(G, z, k, A) for o in places for A in connected_sets(G, o, 6))
                print("  k=%d delta=%.2f R=%2d |U|=%d: vertex sums off by %.0e, z in [%.3f,%.3f], "
                      "min Psi over connected |A|<=6 and all I: %.4f"
                      % (k, delta, R, len(U), s, min(z.values()), max(z.values()), m1))


def test_remark():
    W, a, R, delta = 400, 200, 40, 0.1
    V = range(-W, W + 1)
    E = [(x, x + s) for x in V for s in (1, 2) if x + s <= W]
    for U in ({0}, {0, -a - 1, a + 1}):
        M, x = set(), 1
        while x < W:
            if x in U:
                x += 1; continue
            M |= {(x, x + 1), (-x - 1, -x)}; x += 2
        t = {e: max(delta, 1 - min(abs(p - u) for p in e for u in U) / R) for e in E}
        z = {e: (1 - t[e]) * (e in M) + t[e] / 4 for e in E}
        for x in range(-W + 4, W - 3):
            h = 1 - sum(z[e] for e in ((x - 2, x), (x - 1, x), (x, x + 1), (x, x + 2)))
            if abs(h) > 1e-15:                                     # triangle x, x+1, x+2
                M_ = ((x, x + 1), h / 2), ((x + 1, x + 2), -h / 2), ((x, x + 2), h / 2)
                z.setdefault("corr", []).extend(M_)
        for e, c in z.pop("corr", []):
            z[e] += c
        bd = [e for e in E if (abs(e[0]) <= a) != (abs(e[1]) <= a)]
        assert not any(e in M for e in bd) and sum(abs(u) <= a for u in U) == 1
        print("(4) unmatched points %s: |dA|=%d, z(dA)=%.4f  (6*delta/4=%.3f, 6/4=1.5)"
              % (sorted(U), len(bd), sum(z[e] for e in bd), 6 * delta / 4))


if __name__ == "__main__":
    test_polytope()
    test_identities()
    test_z()
    test_remark()
