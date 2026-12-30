# Curated by Paata Ivanisvili
# Test of Lemma 1 and Theorem 1(a) on graphs whose edges are only C^1, with vertices of degree 1, 2 (corner), 3, 4 and with a cycle.
import numpy as np
from graphroot import Graph, Edge, segment

rng = np.random.default_rng(5)


def bent(a, b, p, q, c, al=1.5):
    """C^1, not C^2 at t = 1/2: chord plus a normal displacement c (|t-1/2|^al - 2^-al)"""
    d = b - a
    f = lambda t: c * (np.abs(np.asarray(t) - 0.5) ** al - 0.5 ** al)
    fp = lambda t: c * al * np.sign(np.asarray(t) - 0.5) * np.abs(np.asarray(t) - 0.5) ** (al - 1)
    return Edge(lambda t: a + d * np.asarray(t) + 1j * d * f(t), lambda t: d + 1j * d * fp(t), p, q, breaks=(0.5,))


graphs = {}
v = [-1 + 0j, 1 + 0j]
graphs['one bent C^1 arc'] = Graph(v, [bent(v[0], v[1], 0, 1, 0.5)])
v = [-1, 0.2 + 0.1j, 1 + 0.9j]
graphs['corner of degree 2'] = Graph(v, [bent(v[0], v[1], 0, 1, 0.3), segment(v[1], v[2], 1, 2)])
v = [0.1 + 0.1j, 1, -0.7 + 0.8j, -0.6 - 0.9j]
graphs['fork with bent edges'] = Graph(v, [bent(v[0], v[1], 0, 1, 0.3), bent(v[0], v[2], 0, 2, -0.4), segment(v[3], v[0], 3, 0)])
v = [0, 1, 1.2j, -1.1 + 0.2j, -0.9j]
graphs['cross with bent edges'] = Graph(v, [bent(v[0], v[1], 0, 1, 0.3), bent(v[2], v[0], 2, 0, 0.2), segment(v[0], v[3], 0, 3),
                                            segment(v[4], v[0], 4, 0)])
v = [-1, 1, 2 + 0.5j, 0.2 + 0.1j, 0.5 - 0.1j]
graphs['closed curve with a tail and an arc inside'] = Graph(v, [bent(v[0], v[1], 0, 1, 1.1), bent(v[1], v[0], 1, 0, 1.3),
                                                                segment(v[1], v[2], 1, 2), segment(v[3], v[4], 3, 4)])
v = [-1, -0.2 + 0.2j, 0.3, 1.1 - 0.3j, 0.4 + 1j, 0.9 + 0.8j]
graphs['three disjoint arcs'] = Graph(v, [bent(v[0], v[1], 0, 1, 0.4), bent(v[2], v[3], 2, 3, -0.5), segment(v[4], v[5], 4, 5)])

for name, G in graphs.items():
    k = G.k
    # Lemma 1: rho^2 = prod(z-c), rho ~ z^k
    zs = np.array([3 + 1j, -2 + 2.5j, 0.35 + 3j, -1.7 - 1.9j, 0.37 + 0.43j])
    pr = np.prod([zs - G.v[j] for j in G.odd], axis=0) if G.odd else np.ones_like(zs)
    err_sq = np.max(np.abs(G.rho_off(zs) ** 2 - pr))
    big = G.rho_off(np.array([1e6 + 2e6j]))[0] / (1e6 + 2e6j) ** k
    Q = rng.normal(size=max(k, 1)) + 1j * rng.normal(size=max(k, 1)) if k else np.array([0.0])
    # sign change across an edge, principal values, Cauchy transform
    worst, wc, ws = 0, 0, 0
    for i, e in enumerate(G.e):
        for t0 in (0.07, 0.31, 0.5, 0.83):
            x = complex(e.z(np.array([t0]))[0]); tau = complex(e.dz(np.array([t0]))[0]); tau /= abs(tau)
            # linear extrapolation of the one-sided values from the distances d and 2d to the edge
            d = 1e-3j * tau
            p = 2 * G.rho_off(np.array([x + d]))[0] - G.rho_off(np.array([x + 2 * d]))[0]
            m = 2 * G.rho_off(np.array([x - d]))[0] - G.rho_off(np.array([x - 2 * d]))[0]
            ws = max(ws, abs(p + m) / abs(p), abs(p - G.rho_plus(i, np.array([t0]))[0]) / abs(p))
            pv, g0 = G.pv(i, t0, Q)
            worst = max(worst, abs(pv) / (np.pi * abs(g0)))
    for z in zs:
        F = np.polyval(Q, z) / G.rho_off(np.array([z]))[0]
        wc = max(wc, abs(G.cauchy(z, Q) - F) / abs(F))
    print(f'{name}: degrees {G.deg}, k = {k}; |rho^2-prod| {err_sq:.1e}; rho/z^k at 2e6: {big:.6f}; '
          f'relative size of rho_+ + rho_- (extrapolated, error O(1e-5)): {ws:.1e}; max |C(nu_Q)|/(pi|g|) on E: {worst:.1e}; Cc nu_Q - Q/rho: {wc:.1e}')
