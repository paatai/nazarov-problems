# Curated by Paata Ivanisvili
"""LP duality test (see lp_certificate.py) for polytopes with circumradius / inradius <= q: facets of a polytope orbit plus many facets tangent to a larger ball."""
import sys
import numpy as np
from scipy.optimize import linprog
from symbody import Sym, group, triangle_rule
from lp_certificate import basis1, tri_grid, circle


class SmoothCut:
    """convex hull-free description: K = {<x,n_i> <= h_i} cap R B ; facets are pieces of planes, rest is a piece of the sphere of radius R"""
    def __init__(self, G, normals, hs, R):
        N, H = [], []
        for n, h in zip(normals, hs):
            n = np.array(n, float)
            n /= np.linalg.norm(n)
            for g in G:
                m = g @ n
                if not any(np.abs(m - q).max() < 1e-9 for q in N):
                    N.append(m)
                    H.append(h)
        self.N, self.H, self.R = np.array(N), np.array(H), R

    def rho(self, w):
        return np.minimum(self.R, 1/np.maximum(1e-12, np.max(w @ (self.N/self.H[:, None]).T, axis=-1)))

    def normals(self, w, tol=1e-9):
        """list of normalized (<n,x>=1) extreme normals at the boundary point in direction w"""
        r = self.rho(w)
        x = r*w
        act = [n/h for n, h in zip(self.N, self.H) if n @ x > h - tol]
        if r > self.R - tol:
            act.append(w/self.R)
        return act


def edge_points(K, m):
    """points in the fundamental region on edges (two or more active constraints): scan circles facet cap sphere and facet cap facet"""
    pts = []
    f = len(K.N)
    for i in range(f):
        ni, hi = K.N[i], K.H[i]
        a = np.array([1., 0, 0]) if abs(ni[0]) < .7 else np.array([0, 1., 0])
        e1 = np.cross(ni, a)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(ni, e1)
        s = np.sqrt(max(K.R**2 - hi**2, 0))
        th = np.arange(m)*2*np.pi/m
        P = hi*ni + s*(np.cos(th)[:, None]*e1 + np.sin(th)[:, None]*e2)
        ok = np.all(P @ K.N.T <= K.H + 1e-9, axis=1)
        pts += list(P[ok])
        for j in range(i):
            nj, hj = K.N[j], K.H[j]
            d = np.cross(ni, nj)
            if np.linalg.norm(d) < 1e-9:
                continue
            d /= np.linalg.norm(d)
            x0 = np.linalg.lstsq(np.array([ni, nj]), np.array([hi, hj]), rcond=None)[0]
            q = K.R**2 - x0 @ x0
            if q <= 0:
                continue
            t = np.linspace(-1, 1, m//3 + 3)*np.sqrt(q)
            P = x0 + t[:, None]*d
            ok = np.all(P @ K.N.T <= K.H + 1e-9, axis=1)
            pts += list(P[ok])
    return np.array(pts)


def in_triangle(P, T, tol=1e-9):
    return np.all(np.linalg.solve(T.T, P.T).T >= -tol, axis=1)


def certificate(S, K, G, T, m=24, M=360, me=120, nf=7, seed=0):
    P = tri_grid(T, m)
    lam = np.concatenate([[1.], S.mult(-1.)])
    A1 = (basis1(S, P).T)*(1 + 2*lam)
    pairs_w, pairs_p = [], []
    for w in P:
        for q in K.normals(w):
            pairs_w.append(w)
            pairs_p.append(q/np.linalg.norm(q))
    ed = edge_points(K, me)
    if len(ed):
        ed = ed[in_triangle(ed, T)]
        for x in ed:
            w = x/np.linalg.norm(x)
            act = K.normals(w, tol=1e-7)
            for i in range(len(act)):
                for j in range(i):
                    for s in np.linspace(0, 1, nf):
                        q = (1 - s)*act[i] + s*act[j]
                        pairs_w.append(w)
                        pairs_p.append(q/np.linalg.norm(q))
            if len(act) > 2:
                rng = np.random.default_rng(seed)
                for _ in range(20):
                    c = rng.dirichlet(np.ones(len(act)))
                    q = c @ np.array(act)
                    pairs_w.append(w)
                    pairs_p.append(q/np.linalg.norm(q))
    W, Q = np.array(pairs_w), np.array(pairs_p)
    rows = []
    for k in range(0, len(W), 400):
        w, q = W[k:k+400], Q[k:k+400]
        C = circle(q, M)
        r2 = K.rho(C.reshape(-1, 3)).reshape(len(q), M)**2
        r2 /= r2.sum(1)[:, None]
        BC = basis1(S, C.reshape(-1, 3)).reshape(S.nb + 1, len(q), M)
        rows.append(basis1(S, w).T + 2*np.einsum('ipm,pm->pi', BC, r2))
    B1 = np.vstack(rows)
    n = S.nb + 1
    A_ub = np.vstack([np.hstack([-A1, np.ones((len(A1), 1))]), np.hstack([B1, np.ones((len(B1), 1))])])
    res = linprog(np.concatenate([np.zeros(n), [-1.]]), A_ub=A_ub, b_ub=np.zeros(len(A_ub)), bounds=[(-1, 1)]*n + [(0, None)], method='highs')
    return -res.fun, res.x[:n], len(B1)


if __name__ == '__main__':
    name, L = sys.argv[1], int(sys.argv[2])
    G, T = group(name)
    S = Sym(name, L, N=max(24, L//2 + 8))
    f = (1 + 5**.5)/2
    if name == 'O':
        L_ = [('rhombic dod.', [(1, 1, 0)], [1.], (1.15, 1.2, 1.25, 1.3, 1.35, 2)), ('cube', [(0, 0, 1)], [1.], (1.15, 1.3, 1.5, 2)),
              ('octahedron', [(1, 1, 1)], [1.], (1.15, 1.3, 1.5, 2)), ('K0', [(1, 1, 0), (27, 17, 0)], [1., 1890/(27**2 + 17**2)**.5/(80/2**.5)], (1.2, 1.3, 2)),
              ('24 facets (1,1,2)', [(1, 1, 2)], [1.], (1.15, 1.3))]
    else:
        L_ = [('dodecahedron', [(0, 1, f)], [1.], (1.1, 1.13, 1.2, 1.3)), ('icosahedron', [(1, 1, 1)], [1.], (1.07, 1.1, 1.2, 1.3)),
              ('30 facets', [(0, 0, 1)], [1.], (1.06, 1.1, 1.2))]
    for nam, nn, hh, Rs in L_:
        for R in Rs:
            K = SmoothCut(G, nn, hh, R)
            t, c, nr = certificate(S, K, G, T)
            print('%-18s R/r %.2f  L %d  constraints %5d  t = %.3e' % (nam, R, L, nr, t), flush=True)
