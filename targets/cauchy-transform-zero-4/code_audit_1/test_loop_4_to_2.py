# Curated by Paata Ivanisvili
# Closes the loop Theorem 4 -> Theorem 2: solve for a tree T, trace the horizontal edges, build the graph E from the traced curves only,
# compute rho from the curves (graphroot.py) and the kernel of M(E). Expected: dim V(E) = 1, Q proportional to the Q of the tree with a real factor,
# the density has one sign on all edges, and the masses are length/pi.
import numpy as np
from numpy.polynomial import chebyshev as Ch
from tree_solver import Tree
from graphroot import Graph, Edge

rng = np.random.default_rng(11)
L = lambda: float(rng.uniform(0.5, 1.5))
P = {}
P['fork'] = (Tree([[0], [1], [2], [0, 1, 2]], [('h', 3, 0, L()), ('h', 3, 1, L()), ('h', 3, 2, L())]), (0, 1),
             np.array([1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3), 0]))
P['right-angled corner (h,h,down) + arc'] = (
    Tree([[0], [1], [0, 1, 2], [2, 3], [3]], [('h', 2, 0, L()), ('h', 2, 1, L()), ('v', 3, 2, L()), ('h', 3, 4, L())]), (0, 1),
    np.array([1, 1j, 0, -1 - 1j, -2 - 2j]))
P['two arcs, generic'] = (
    Tree([[0], [1], [0, 1, 4], [2], [3], [2, 3, 5], [4, 5]],
         [('h', 0, 2, L()), ('h', 2, 1, L()), ('h', 3, 5, L()), ('h', 5, 4, L()), ('v', 2, 6, L()), ('v', 5, 6, L())]), (0, 1),
    np.array([-1, 1, 0, 1 + 2j, -1 + 2j, 2j, 1j]))
P['(h,down,h,down), three arcs'] = (
    Tree([[0, 2, 1, 3], [0], [1], [2, 4], [3, 5], [4], [5]],
         [('h', 0, 1, L()), ('h', 0, 2, L()), ('v', 3, 0, L()), ('v', 4, 0, L()), ('h', 3, 5, L()), ('h', 4, 6, L())]), (2, 1),
    np.array([0, 1, -1, 1j, -1j, 2j, -2j]))
P['fork + arc, foot inside a prong'] = (
    Tree([[0, 1, 2], [3], [1], [2], [0, 3, 4], [4, 5], [5, 6], [6]],
         [('h', 0, 4, L()), ('h', 0, 2, L()), ('h', 0, 3, L()), ('h', 4, 1, L()), ('v', 4, 5, L()), ('v', 6, 5, L()), ('h', 6, 7, L())]),
    (3, 2), np.array([0, 2, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3), 1, 1 + 1j, 1 + 2j, 1 + 3j]))


def edge_curve(T, z, e):
    """traced edge as a Chebyshev series in s; t = l s^{(r_x+2)/2} near x, blended so that the curve is smooth at both ends"""
    ty, x, y, l = T.edges[e]
    A = {j: T.half_point(z, x, j, l / 2) for j in range(1, 2 * (T.r[x] + 2), 2)}
    B = {j: T.half_point(z, y, j, l / 2) for j in range(1, 2 * (T.r[y] + 2), 2)}
    (i, j), = [(i, j) for i in A for j in B if abs(A[i] - B[j]) < 1e-6 * np.max(np.abs(z - z[x]))]
    # two pieces [x, middle], [middle, y]; on each piece z is analytic in s, t = (l/2) s^{(r+2)/2}
    out = []
    for v, idx, r in ((x, i, T.r[x]), (y, j, T.r[y])):
        n = 30
        s = (Ch.chebpts1(n) + 1) / 2
        q = np.array([T.half_point(z, v, idx, l / 2 * ss ** ((r + 2) / 2)) for ss in s])
        out.append(Ch.chebfit(2 * s - 1, q, n - 1))
    return out


for name, (T, fix, lay) in P.items():
    lay = lay.astype(complex)
    good = None
    for a in range(60):
        amp = 0.3 * a / 60
        z0 = lay + amp * (rng.normal(size=T.V) + 1j * rng.normal(size=T.V))
        if a >= 60:      # no layout start worked: plain random starts
            z0 = rng.normal(size=T.V) + 1j * rng.normal(size=T.V)
        z0 = (z0 - z0[fix[0]]) / (z0[fix[1]] - z0[fix[0]])
        with np.errstate(all='ignore'):
            z, res = T.solve(z0, fix)
            if res < 1e-9 and T.check(z)[0]:
                good = z
                break
    if good is None and T.V == 5:      # corner pattern: continuation from the tree with all lengths 1 (corner_continuation.py)
        lt = np.array([e[3] for e in T.edges])
        z = np.array([0, 1, 0.5 + 0.3535j, 0.5 + 0.60903j, 0.5 + 0.62837j])
        for i in range(0, 41):
            Ti = Tree(T.cyc, [(e[0], e[1], e[2], 1 + (e[3] - 1) * i / 40) for e in T.edges])
            z, res = Ti.solve(z, fix)
        if res < 1e-9 and T.check(z)[0]:
            good = z
    if good is None:
        print(name, ': no start converged to the pattern'); continue
    z = good
    print('   ', name, 'vertices', np.round(z, 5))
    verts = list(z)
    edges, mass = [], []
    for e, (ty, x, y, l) in enumerate(T.edges):
        if ty != 'h':
            continue
        c1, c2 = edge_curve(T, z, e)
        mid = len(verts); verts.append(complex(Ch.chebval(1.0, c1)))
        for v, c in ((x, c1), (y, c2)):
            d = Ch.chebder(c)
            edges.append(Edge(lambda t, c=c: Ch.chebval(2 * np.asarray(t) - 1, c), lambda t, d=d: 2 * Ch.chebval(2 * np.asarray(t) - 1, d), v, mid))
            mass.append(l / (2 * np.pi))
    used = sorted({v for ed in edges for v in (ed.p, ed.q)})
    ren = {v: i for i, v in enumerate(used)}
    for ed in edges:
        ed.p, ed.q = ren[ed.p], ren[ed.q]
    G = Graph([verts[v] for v in used], edges)
    w, ker = G.kernel(tol=1e-7)
    # Q of the tree: zeros of F^2 = Q^2/prod_{odd}(z-c)
    zeros = []
    for v in range(T.V):
        odd = T.r[v] % 2
        zeros += [z[v]] * ((T.r[v] + odd) // 2)
    Q = np.poly(zeros)[::-1] * T.m if zeros else np.array([T.m])
    line = f'{name}: k = {G.k}, eigenvalues/max ' + ' '.join(f'{x / w[-1]:.0e}' for x in w) + f'; dim V(E) = {len(ker)}'
    if len(ker) == 1:
        q = ker[0]
        fac = Q[-1] / q[-1]
        t = np.linspace(0.02, 0.98, 25)
        g = np.concatenate([G.sdens(i, t, Q) for i in range(len(G.e))])
        line += (f'; |Q_tree/Q_kernel - real const| = {max(abs(fac.imag) / abs(fac), np.max(np.abs(Q - fac * q)) / np.max(np.abs(Q))):.0e}'
                 f'; min g = {np.min(g.real):.4f}, max |Im g|/|g| = {np.max(np.abs(g.imag) / np.abs(g)):.0e}'
                 f'; masses minus length/pi: {np.max(np.abs(G.masses(Q) - np.array(mass))):.0e}')
    print(line)
