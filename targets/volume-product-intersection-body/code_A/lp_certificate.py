# Curated by Paata Ivanisvili
"""LP duality test for Problem 5 in R^3 (Euclidean structure fixed, finite symmetry group).
Find u (invariant harmonics of degree <= L) with
    u(p) + 2 (mean of u over the circle p^perp)                 >=  t   for all p,
    u(w) + 2 (mean of u over dK cap p^perp, cone measure)       <= -t   for all contact pairs (w,p) of K,
maximal t for |coefficients| <= 1.  t = 0 means: there are measures alpha, beta >= 0 as needed for the rigidity argument."""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from symbody import Sym, triangle_rule


class Poly:
    def __init__(self, S, normals, hs):
        G = S.G
        N, H = [], []
        for n, h in zip(normals, hs):
            n = np.array(n, float)
            n /= np.linalg.norm(n)
            for g in G:
                m = g @ n
                if not any(np.abs(m - q).max() < 1e-9 for q in N):
                    N.append(m)
                    H.append(h)
        self.N, self.H = np.array(N), np.array(H)
        D = self.N/self.H[:, None]
        hull = ConvexHull(D)
        V = []
        for eq in hull.equations:
            v = -eq[:3]/eq[3]
            if not any(np.abs(v - q).max() < 1e-8 for q in V):
                V.append(v)
        self.V = np.array(V)

    def rho(self, w):
        return 1/np.max(w @ (self.N/self.H[:, None]).T, axis=-1)

    def h(self, p):
        return np.max(p @ self.V.T, axis=-1)


def circle(p, M):
    a = np.where(np.abs(p[:, :1]) < .7, [[1., 0, 0]], [[0, 1., 0]])
    e1 = np.cross(p, a)
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(p, e1)
    t = np.arange(M)*np.pi/M
    return e1[:, None]*np.cos(t)[None, :, None] + e2[:, None]*np.sin(t)[None, :, None]


def basis1(S, x):
    return np.vstack([np.ones(x.shape[0]), S.basis_at(x)])


def tri_grid(T, m):
    P = []
    for i in range(m + 1):
        for j in range(m + 1 - i):
            q = (i*T[0] + j*T[1] + (m - i - j)*T[2])/m
            P.append(q/np.linalg.norm(q))
    return np.array(P)


def certificate(S, K, m=26, M=360, ne=21):
    P = tri_grid(S.T, m)
    lam = np.concatenate([[1.], S.mult(-1.)])
    A1 = (basis1(S, P).T)*(1 + 2*lam)                 # >= t
    # contact pairs (vertex, p)
    C = circle(P, M)
    r2 = K.rho(C.reshape(-1, 3)).reshape(len(P), M)**2
    r2 /= r2.sum(1)[:, None]
    BC = basis1(S, C.reshape(-1, 3)).reshape(S.nb + 1, len(P), M)
    EP = np.einsum('ipm,pm->pi', BC, r2)
    val = P @ K.V.T
    rows = []
    BV = basis1(S, K.V/np.linalg.norm(K.V, axis=1)[:, None]).T
    for i in range(len(P)):
        for j in np.nonzero(val[i] > val[i].max() - 1e-9)[0]:
            rows.append(BV[j] + 2*EP[i])
    # contact pairs (facet point, facet normal): facets through the fundamental triangle
    fac = P @ (K.N/K.H[:, None]).T
    used = np.unique(np.nonzero(fac > fac.max(1)[:, None] - 1e-9)[1])
    CN = circle(K.N[used], M)
    rn = K.rho(CN.reshape(-1, 3)).reshape(len(used), M)**2
    rn /= rn.sum(1)[:, None]
    EN = np.einsum('ipm,pm->pi', basis1(S, CN.reshape(-1, 3)).reshape(S.nb + 1, len(used), M), rn)
    BP = basis1(S, P).T
    for i in range(len(P)):
        for a, f in enumerate(used):
            if fac[i, f] > fac[i].max() - 1e-9:
                rows.append(BP[i] + 2*EN[a])
    # contact pairs (edge point, normal of the edge)
    inc = np.abs(K.V @ (K.N/K.H[:, None]).T - 1) < 1e-8
    seen = set()
    for a in used:
        for b in range(len(K.N)):
            vs = np.nonzero(inc[:, a] & inc[:, b])[0]
            if b == a or len(vs) != 2 or (min(a, b), max(a, b)) in seen:
                continue
            seen.add((min(a, b), max(a, b)))
            s1 = np.linspace(0, 1, ne)[:, None]
            W = (1 - s1)*K.V[vs[0]] + s1*K.V[vs[1]]
            W /= np.linalg.norm(W, axis=1)[:, None]
            Q = (1 - s1)*K.N[a]/K.H[a] + s1*K.N[b]/K.H[b]
            Q /= np.linalg.norm(Q, axis=1)[:, None]
            CQ = circle(Q, M)
            rq = K.rho(CQ.reshape(-1, 3)).reshape(ne, M)**2
            rq /= rq.sum(1)[:, None]
            EQ = np.einsum('ipm,pm->pi', basis1(S, CQ.reshape(-1, 3)).reshape(S.nb + 1, ne, M), rq)
            BW = basis1(S, W).T
            rows.extend((BW[:, None] + 2*EQ[None]).reshape(-1, S.nb + 1))
    B1 = np.array(rows)
    n = S.nb + 1
    A_ub = np.vstack([np.hstack([-A1, np.ones((len(A1), 1))]), np.hstack([B1, np.ones((len(B1), 1))])])
    res = linprog(np.concatenate([np.zeros(n), [-1.]]), A_ub=A_ub, b_ub=np.zeros(len(A_ub)),
                  bounds=[(-1, 1)]*n + [(0, None)], method='highs')
    return -res.fun, res.x[:n], res, (P, A1, B1)


if __name__ == '__main__':
    L = int(sys.argv[2])
    S = Sym(sys.argv[1], L, N=max(24, L//2 + 8))
    S.G, S.T = __import__('symbody').group(sys.argv[1])
    gram = (S.B*S.w) @ S.B.T
    print(sys.argv[1], 'L', L, 'unknowns', S.nb + 1, 'orthonormality error %.1e' % np.abs(gram - np.eye(S.nb)).max())
    f = (1 + 5**.5)/2
    if sys.argv[1] == 'O':
        L_ = [('cube', [(0, 0, 1)], [1]), ('octahedron', [(1, 1, 1)], [1]), ('rhombic dodecahedron', [(1, 1, 0)], [1]),
              ('cuboctahedron', [(0, 0, 1), (1, 1, 1)], [1, 2/3**.5]), ('truncated cube', [(0, 0, 1), (1, 1, 1)], [1, 1.45]),
              ('K0', [(1, 1, 0), (27, 17, 0)], [80/2**.5, 1890/(27**2 + 17**2)**.5]),
              ('(1,2,3)-facets', [(1, 2, 3)], [1])]
    else:
        L_ = [('dodecahedron', [(0, 1, f)], [1]), ('icosahedron', [(1, 1, 1)], [1]), ('rhombic triacontahedron', [(0, 0, 1)], [1]),
              ('(1,2,3)-facets', [(1, 2, 3)], [1])]
    for nam, nn, hh in L_:
        K = Poly(S, nn, hh)
        t, c = certificate(S, K, m=int(sys.argv[3]))[:2]
        print('%-26s facets %3d vertices %3d   t = %.3e   c %s' % (nam, len(K.N), len(K.V), t, np.round(c[:7], 3)))
