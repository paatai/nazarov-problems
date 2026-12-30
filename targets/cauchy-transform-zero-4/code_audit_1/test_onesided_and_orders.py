# Curated by Paata Ivanisvili
# (1) Section 5, Step 4 assumes H(v_0+-y) < u_0 on both sides of v_0. Example two intervals on a line: a vertical edge of T has only one side
#     in O at the levels between H_1 and H_2, so the one-sided case does occur (as soon as the levels of the arcs are different).
# (2) Random marked plane trees with (T1)-(T3): sum of the orders r_x is -2, r_x+2 >= number of horizontal edges, k >= N.
import numpy as np
from tree_solver import Tree

# (1) E = [0,1] u [1.5,3], Q = z - l
a1, b1, a2, b2 = 0.0, 1.0, 1.5, 3.0
x, w = np.polynomial.legendre.leggauss(80)


def gap_int(l, lo, hi, f):
    """int over [lo,hi] with square root singularities at both ends"""
    t = (x + 1) * np.pi / 2
    s = (lo + hi) / 2 - (hi - lo) / 2 * np.cos(t)
    return np.sum(w * np.pi / 2 * (hi - lo) / 2 * np.sin(t) * f(s))


for l in (1.2, 1.247, 1.35):
    F = lambda s: (l - s) / np.sqrt(np.abs((s - a1) * (s - b1) * (s - a2) * (s - b2)))
    t = np.linspace(0, 1, 200001)[1:-1]
    # U(l)-H_1 and U(l)-H_2 by quadrature on the two parts of the gap (F > 0 left of l, F < 0 right of l)
    th = lambda lo, hi, side: None
    up = gap_int(l, b1, 2 * l - b1, lambda s: np.where(s < l, np.abs(F(s)), 0)) if False else None
    s = np.linspace(0, 1, 40001); s = (s[1:] + s[:-1]) / 2
    left = np.sum(np.abs(F(b1 + (l - b1) * s ** 2)) * 2 * s * (l - b1)) / len(s)
    right = np.sum(np.abs(F(a2 - (a2 - l) * s ** 2)) * 2 * s * (a2 - l)) / len(s)
    print(f'l = {l}: slit heights U(l)-H_1 = {left:.5f}, U(l)-H_2 = {right:.5f}; one-sided levels: {abs(left-right):.5f}')

# (2)
rng = np.random.default_rng(7)
ok = 0
tries = 0
stat = {}
while ok < 3000 and tries < 2000000:
    tries += 1
    V = int(rng.integers(2, 10))
    par = [None] + [int(rng.integers(0, j)) for j in range(1, V)]
    edges, cyc = [], [[] for _ in range(V)]
    for j in range(1, V):
        ty = 'h' if rng.random() < 0.55 else 'v'
        p, q = (j, par[j]) if rng.random() < 0.5 else (par[j], j)
        edges.append((ty, p, q, 1.0))
        for y in (j, par[j]):
            cyc[y].insert(int(rng.integers(0, len(cyc[y]) + 1)), j - 1)
    try:
        T = Tree(cyc, edges)     # raises ValueError if (T1)-(T3) fail; asserts sum r = -2 and integrality
    except ValueError:
        continue
    ok += 1
    dh = [sum(1 for e in cyc[y] if edges[e][0] == 'h') for y in range(V)]
    assert all(T.r[y] + 2 >= dh[y] and (T.r[y] - dh[y]) % 2 == 0 for y in range(V))
    # components of E
    comp = list(range(V))

    def find(u):
        while comp[u] != u:
            u = comp[u]
        return u
    for (ty, p, q, l) in edges:
        if ty == 'h':
            comp[find(p)] = find(q)
    N = len({find(y) for y in range(V) if dh[y] > 0})
    k = sum(1 for y in range(V) if dh[y] % 2) // 2
    kk = sum(1 for y in range(V) if T.r[y] % 2) // 2
    assert k == kk and k >= N
    stat[(V - 1)] = stat.get(V - 1, 0) + 1
print(f'random marked plane trees with (T1)-(T3): {ok} of {tries} random trees; sum r = -2, r+2 >= d, r = d mod 2, k >= N in all of them; '
      f'number of trees by edges: {dict(sorted(stat.items()))}')
