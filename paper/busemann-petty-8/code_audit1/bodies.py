# Curated by Paata Ivanisvili
"""Numerical tests of Section 3 of the paper (paper audit 1; evidence only).
For isotropic polytopes in R^3 (convex hulls of +-x_i, stretched before the normalization) and some named bodies:
Phi(K) of (2.4), the bounds (2.8), (2.9) of Lemma 2.6, each link of the chain (3.4), the estimate Phi >= 1+V of Remark 3.6; then the constant of Remark 3.7."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.integrate import quad

rng = np.random.default_rng(8)
x, w = np.polynomial.legendre.leggauss(40)
ph = (np.arange(80) + .5)*np.pi/40
U = np.array([[np.sqrt(1-a*a)*np.cos(p), np.sqrt(1-a*a)*np.sin(p), a] for a in x for p in ph])
WU = np.repeat(w/2, 80)/80
th = (np.arange(400) + .5)*np.pi/400
CS = np.stack([np.cos(th), np.sin(th)], 1)
E1 = np.cross(U, np.where(np.abs(U[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]]))
E1 /= np.linalg.norm(E1, axis=1)[:, None]
E2 = np.cross(U, E1)


def isotropic(P):
    for _ in range(3):                                      # exact second moments of the simplices (0, facet)
        h = ConvexHull(P)
        M = np.zeros((3, 3))
        for s in h.simplices:
            T = P[s]
            v = abs(np.linalg.det(T))/6
            S = T.sum(0)
            M += v/20*(T.T @ T + np.outer(S, S))
        lam, Q = np.linalg.eigh(M)
        P = P @ (Q @ np.diag(lam**-.5) @ Q.T)*np.linalg.det(M)**(1/6)
    return P


def test(P):
    P = isotropic(P)
    h = ConvexHull(P)
    A, c = h.equations[:, :3], -h.equations[:, 3]
    F = A/c[:, None]
    rho = lambda X: 1/np.max(X @ F.T, axis=1)
    r = rho(U)
    m1 = WU @ r
    a = np.empty(len(U))
    for i in range(0, len(U), 200):
        D = CS[:, 0][None, :, None]*E1[i:i+200, None, :] + CS[:, 1][None, :, None]*E2[i:i+200, None, :]
        a[i:i+200] = (rho(D.reshape(-1, 3))**2).reshape(-1, len(th)).mean(1)
    r, a, s, v = r/m1, a/m1**2, h.area/(4*np.pi)/m1**2, h.volume*3/(4*np.pi)/m1**3
    q = 1 + r + r**2 + r**3 + r**4
    X_ = r - 1
    V = WU @ X_**2
    e1, e2 = WU @ (X_*(1-q/18))**2, WU @ (X_*(1+r-q/6))**2
    X, Y, Z = 8*V - 4.9*e1, v - 1, 45/32*(WU @ (r*r-1)**2) + 35/32*e2
    W = (2*Y + Z)/3
    a3, a4 = WU @ a**3, WU @ a**4
    Phi = s**3*a3**4/(v**2*a4**3)
    hK = np.max(P @ U.T, axis=0)
    ok = [s >= 1+X-1e-3, X >= W-1e-3, (1+W)**3 >= v*v*(1+Z)-1e-3, (1+Z)*a3**4 >= a4**3*(1-1e-3), Phi >= 1+V-1e-3,
          hK.max()/hK.min() <= 1.8258, a.max()/a.min() <= 2.7**.5+1e-3]
    return Phi, V, all(ok)


cube = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
octa = np.vstack([np.eye(3), -np.eye(3)])
g = (1 + 5**.5)/2
ico = np.array([p for i in (-1, 1) for j in (-g, g) for p in ([0, i, j], [i, j, 0], [j, 0, i])], float)
c = np.array([[np.cos(t), np.sin(t), z] for t in np.arange(60)*np.pi/30 for z in (-1, 1)])
dc = np.vstack([np.array([[np.cos(t), np.sin(t), 0] for t in np.arange(60)*np.pi/30]), [[0, 0, 1], [0, 0, -1]]])
print("Curated by Paata Ivanisvili\nOutput of bodies.py (evidence only)")
for name, P in (("cube", cube), ("octahedron", octa), ("icosahedron", ico), ("cylinder", c), ("double cone", dc)):
    print("%-12s Phi = %.4f, V = %.5f, all links of the chain hold: %s" % ((name,)+test(P)), flush=True)
res = []
for k in range(150):
    m = rng.integers(3, 14)
    P = rng.normal(size=(m, 3))*np.exp(rng.normal(size=3))
    if k % 2:
        P /= np.linalg.norm(P/np.exp(rng.normal(size=3)*.5), axis=1)[:, None]
    res.append(test(np.vstack([P, -P])))
print("150 random polytopes: min Phi = %.4f, min (Phi-1)/V = %.2f, all links of the chain hold: %s" % (min(r[0] for r in res), min((r[0]-1)/r[1] for r in res), all(r[2] for r in res)))
G = lambda t: np.pi if t >= 1 else 2*(t*np.sqrt(1-t*t) + np.arcsin(t))
J = [quad(lambda t: (G(t)/t)**p, 1e-12, 1, epsabs=1e-12)[0] + np.pi**p/(p-1) for p in (3, 4)]
print("Remark 3.7: (4/9) J_3^4/J_4^3 = %.6f" % (4/9*J[0]**4/J[1]**3))
