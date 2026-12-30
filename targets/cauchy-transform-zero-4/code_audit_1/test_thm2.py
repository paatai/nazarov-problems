# Curated by Paata Ivanisvili
# Test of Theorem 2 (a), (b), (c), (e), (f), (g) and Proposition 3: kernel of M(E) for small examples.
import numpy as np
from graphroot import Graph, Edge, segment

I = 1j


def curve(z, dz, p, q, breaks=()):
    return Edge(lambda t: z(np.asarray(t)), lambda t: dz(np.asarray(t)), p, q, breaks)


def show(name, G, comps, note=''):
    w, ker = G.kernel(tol=1e-9)
    print(f'{name}: M = {len(G.e)}, 2k = {2*G.k}, components N = {len(comps)}; eigenvalues of M(E)/max: '
          + ' '.join(f'{x/w[-1]:.1e}' for x in w) + f'; dim V(E) = {len(ker)} {note}')
    for q in ker:
        j = np.argmax(np.abs(q))
        c = q / np.abs(q[j])
        sg = []
        for i in range(len(G.e)):
            t = np.linspace(0.01, 0.99, 41)
            g = G.sdens(i, t, c)
            sg.append(('+' if np.all(g.real > 0) else '-' if np.all(g.real < 0) else '+-') + f'(im {np.max(np.abs(g.imag)):.0e})')
        m = G.masses(c)
        print('    Q =', np.round(c, 5), ' signs of g on the edges:', ' '.join(sg), ' masses of the components:',
              np.round([sum(m[i] for i in cc).real for cc in comps], 5))


show('segment [0,1]', Graph([0, 1], [segment(0, 1, 0, 1)]), [[0]])
al = 0.7
show('arc of the unit circle', Graph([np.exp(-I * al), np.exp(I * al)],
     [curve(lambda t: np.exp(I * al * (2 * t - 1)), lambda t: 2j * al * np.exp(I * al * (2 * t - 1)), 0, 1)]), [[0]])
show('segments [0,1], [1.5,3]', Graph([0, 1, 1.5, 3], [segment(0, 1, 0, 1), segment(1.5, 3, 2, 3)]), [[0], [1]])
show('parallel segments [0,1], [0,1]+i', Graph([0, 1, I, 1 + I], [segment(0, 1, 0, 1), segment(I, 1 + I, 2, 3)]), [[0], [1]])
c = [np.sqrt(-1 + I), np.sqrt(1 + I)]
rt = lambda s: curve(lambda t: s * np.sqrt(2 * t - 1 + I), lambda t: s / np.sqrt(2 * t - 1 + I), 0, 1)
G = Graph([c[0], c[1], -c[0], -c[1]], [rt(1), curve(lambda t: -np.sqrt(2 * t - 1 + I), lambda t: -1 / np.sqrt(2 * t - 1 + I), 2, 3)])
show('z^2-i in [-1,1]', G, [[0], [1]])
# rays of (g)
for i in range(2):
    t = np.array([0.1, 0.4, 0.8]); x = G.e[i].z(t); tau = G.e[i].dz(t) / np.abs(G.e[i].dz(t)); d = I * G.rho_plus(i, t) / tau
    print('    (g): (0-z)/direction of l_z =', np.round((0 - x) / d, 6))
v = [0, 1, I, -1, -I]
show('cross [-1,1] u [-i,i]', Graph(v, [segment(0, v[j], 0, j) for j in range(1, 5)]), [[0, 1, 2, 3]])
w3 = np.exp(2j * np.pi / 3)
v = [0, 1, w3, w3 ** 2]
show('fork z^3 in [0,1]', Graph(v, [segment(0, v[j], 0, j) for j in range(1, 4)]), [[0, 1, 2]])
v = [0, 1, w3 * 0.6, w3 ** 2]
show('fork with 120 degrees and lengths 1, 0.6, 1 (straight)', Graph(v, [segment(0, v[j], 0, j) for j in range(1, 4)]), [[0, 1, 2]])
v = [0, 1, I, -1]
show('T-shape with right angles', Graph(v, [segment(0, v[j], 0, j) for j in range(1, 4)]), [[0, 1, 2]])
s2, s3 = np.sqrt(2), np.sqrt(3)
v = [0, 1, I, -1, -I, s2, s3, -s2, -s3]
show('z^2 in [-1,1] u [2,3]', Graph(v, [segment(0, v[j], 0, j) for j in range(1, 5)] + [segment(s2, s3, 5, 6), segment(-s2, -s3, 7, 8)]),
     [[0, 1, 2, 3], [4], [5]])
v = [0, 1, -1, I * s2, I * s3, -I * s2, -I * s3]
show('z^2 in [-3,-2] u [0,1]', Graph(v, [segment(0, 1, 0, 1), segment(0, -1, 0, 2), segment(v[3], v[4], 3, 4), segment(v[5], v[6], 5, 6)]),
     [[0, 1], [2], [3]])
# signed real solution on a graph with a cycle: ellipse with foci +-1 (level curve) and [-1,1]
A, B = np.cosh(0.6), np.sinh(0.6)
ell = lambda s: curve(lambda t: A * np.cos(np.pi * (t + s)) + 1j * B * np.sin(np.pi * (t + s)),
                      lambda t: np.pi * (-A * np.sin(np.pi * (t + s)) + 1j * B * np.cos(np.pi * (t + s))), int(s), 1 - int(s))
show('ellipse with foci -1, 1 and the segment [-1,1]', Graph([A, -A, -1, 1], [ell(0), ell(1), segment(-1, 1, 2, 3)]), [[0, 1], [2]],
     '(a cycle: only signed solutions)')
