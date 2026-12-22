# Curated by Paata Ivanisvili
"""Problem 8 in R^3 as a weighted Urysohn inequality.  A solution K satisfies  int h_K A^4 <= int h_E A^4 for all ellipsoids E with |E| = |K|.
In the position where A^4 has no harmonic part of degree 2 put  M = E h, v = (|K|/|B|)^(1/3), W = A^4/E A^4, w = W-1, G = 1 - V(K,K,B)/(|B| M^2).
Then v/M <= sqrt(1-G).  Printed:  true ratio  -E[h w]/(M-v)  and the Cauchy-Schwarz version  sqrt(G)|w|_*/(1-sqrt(1-G)),
|w|_*^2 = sum_{k>=4} |w_k|^2/(k(k+1)/2-1)."""
import sys
import numpy as np
from scipy.spatial import ConvexHull

nz, nph = 24, 60
z, wz = np.polynomial.legendre.leggauss(2*nz)
ph = (np.arange(nph) + .5)*2*np.pi/nph
Z, P = np.meshgrid(z[nz:], ph, indexing='ij')
U = np.stack([np.sqrt(1 - Z**2)*np.cos(P), np.sqrt(1 - Z**2)*np.sin(P), Z], -1).reshape(-1, 3)
SW = (np.repeat(wz[nz:], nph)/nph)
SW = SW/SW.sum()
TT = (np.arange(120) + .5)*np.pi/120
a0 = np.where(np.abs(U[:, :1]) < .7, [[1., 0, 0]], [[0, 1., 0]])
E1 = np.cross(U, a0)
E1 /= np.linalg.norm(E1, axis=1)[:, None]
E2 = np.cross(U, E1)
CIR = E1[:, None]*np.cos(TT)[None, :, None] + E2[:, None]*np.sin(TT)[None, :, None]
t = np.clip(U @ U.T, -1, 1)
Kstar = np.zeros_like(t)
p0, p1 = np.ones_like(t), t.copy()
Pk = {}
for k in range(1, 33):
    if k % 2 == 0 and k >= 2:
        Pk[k] = None
        if k >= 4:
            Kstar += (2*k + 1)*p1/(k*(k + 1)/2 - 1)
        if k == 2:
            P2 = 5*p1.copy()
    p0, p1 = p1, ((2*k + 1)*t*p1 - k*p0)/(k + 1)


def data(V):
    """V: vertices (symmetric set)."""
    hull = ConvexHull(V)
    n, c = hull.equations[:, :3], -hull.equations[:, 3]
    N = n/c[:, None]
    h = np.max(np.abs(U @ V.T), 1)
    g = np.max(np.abs(CIR.reshape(-1, 3) @ N.T), 1).reshape(len(U), -1)
    A = np.pi*(1/g**2).mean(1)
    return h, A, hull.volume, hull.area


def position(V, itmax=60):
    for _ in range(itmax):
        h, A, vol, ar = data(V)
        W = SW*A**4
        W /= W.sum()
        S = 3*np.einsum('i,ia,ib->ab', W, U, U)
        if np.abs(S - np.eye(3)).max() < 1e-7:
            break
        # weight should be isotropic: int h_E A^4 minimal at E = B
        lam, Q = np.linalg.eigh(S)
        T = Q @ np.diag(lam**.35) @ Q.T
        T /= np.linalg.det(T)**(1/3)
        V = V @ T
    return V, h, A, vol, ar


def ratios(V):
    V, h, A, vol, ar = position(V)
    M = SW @ h
    v = (vol/(4*np.pi/3))**(1/3)
    G = 1 - ar/(4*np.pi*M*M)
    W = A**4/(SW @ A**4)
    w = W - 1
    star = np.sqrt(max((SW*w) @ Kstar @ (SW*w), 0))
    true = -(SW @ (h*w))/(M - v)
    cs = np.sqrt(G)*star/(1 - np.sqrt(1 - G))
    return true, cs, G, np.sqrt(SW @ w**2), star, (M - v)/M, np.log(A.max()/A.min())


if __name__ == '__main__':
    f = (1 + 5**.5)/2
    sgn = np.array([(i, j, k) for i in (1, -1) for j in (1, -1) for k in (1, -1)], float)
    cube = sgn
    octa = np.vstack([np.eye(3), -np.eye(3)])
    ico = np.array([(0, s, t*f) for s in (1, -1) for t in (1, -1)] + [(s, t*f, 0) for s in (1, -1) for t in (1, -1)] + [(t*f, 0, s) for s in (1, -1) for t in (1, -1)])
    dod = np.vstack([sgn] + [np.array([p]) for p in [(0, s/f, t*f) for s in (1, -1) for t in (1, -1)] + [(s/f, t*f, 0) for s in (1, -1) for t in (1, -1)] + [(t*f, 0, s/f) for s in (1, -1) for t in (1, -1)]])
    rd = np.vstack([sgn, 2*octa])
    cyl = np.array([(np.cos(a), np.sin(a), s) for a in np.arange(48)*2*np.pi/48 for s in (1, -1)])
    cone = np.array([(np.cos(a), np.sin(a), 0) for a in np.arange(48)*2*np.pi/48] + [(0, 0, 1), (0, 0, -1)])
    hexp = np.array([(np.cos(a), np.sin(a), s) for a in np.arange(6)*np.pi/3 for s in (1, -1)])
    for nam, V in (('cube', cube), ('octahedron', octa), ('icosahedron', ico), ('dodecahedron', dod), ('rhombic dod.', rd), ('cylinder', cyl), ('double cone', cone), ('hexagonal prism', hexp)):
        r = ratios(V)
        print('%-16s true %.3f  CS %.3f  G %.4f |w| %.3f |w|_* %.3f  (M-v)/M %.4f  osc log A %.3f' % ((nam,) + r))
    rng = np.random.default_rng(0)
    R = []
    for i in range(int(sys.argv[1])):
        m = rng.integers(3, 14)
        X = rng.normal(size=(m, 3))
        if rng.random() < .5:
            X /= np.linalg.norm(X, axis=1)[:, None]
        R.append(ratios(np.vstack([X, -X])))
    R = np.array(R)
    print(len(R), 'random symmetric polytopes: max true %.3f, max CS %.3f, max |w| %.3f, max G %.3f, max osc log A %.3f' % (R[:, 0].max(), R[:, 1].max(), R[:, 3].max(), R[:, 2].max(), R[:, 6].max()))
