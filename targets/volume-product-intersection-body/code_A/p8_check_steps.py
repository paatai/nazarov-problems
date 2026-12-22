# Curated by Paata Ivanisvili
"""Floating point check of every step of the proof for Problem 8 in R^3, for random symmetric polytopes and some special bodies in isotropic position.
Normalization E rho^2 = 1.  Columns: see the text."""
import sys
import numpy as np
from scipy.spatial import ConvexHull

nz, nph, M = 40, 100, 180
z, wz = np.polynomial.legendre.leggauss(2*nz)
ph = (np.arange(nph) + .5)*2*np.pi/nph
Z, P = np.meshgrid(z[nz:], ph, indexing='ij')
U = np.stack([np.sqrt(1 - Z**2)*np.cos(P), np.sqrt(1 - Z**2)*np.sin(P), Z], -1).reshape(-1, 3)
SW = np.repeat(wz[nz:], nph)/nph
SW = SW/SW.sum()
E = lambda f: SW @ f
TT = (np.arange(M) + .5)*np.pi/M
a0 = np.where(np.abs(U[:, :1]) < .7, [[1., 0, 0]], [[0, 1., 0]])
E1 = np.cross(U, a0)
E1 /= np.linalg.norm(E1, axis=1)[:, None]
E2 = np.cross(U, E1)
Y = [np.sqrt(15)*U[:, 0]*U[:, 1], np.sqrt(15)*U[:, 0]*U[:, 2], np.sqrt(15)*U[:, 1]*U[:, 2], np.sqrt(15)/2*(U[:, 0]**2 - U[:, 1]**2), np.sqrt(5)/2*(3*U[:, 2]**2 - 1)]
proj2 = lambda f: sum(E(f*y)**2 for y in Y)


def gauge(V):
    H = ConvexHull(V)
    return H.equations[:, :3]/-H.equations[:, 3][:, None], H.volume, H.area


def covariance(V):
    H = ConvexHull(V)
    C, vol = np.zeros((3, 3)), 0
    for s in H.simplices:
        T = V[s]
        d = abs(np.linalg.det(T))/6
        m = T.sum(0)/4
        # second moments of the simplex with vertices 0 and the rows of T
        C += d*(T.T @ T + np.outer(T.sum(0), T.sum(0)))/20
        vol += d
    return C/vol


def isotropic(V):
    C = covariance(V)
    w, Q = np.linalg.eigh(C)
    return V @ (Q @ np.diag(w**-.5) @ Q.T)


def steps(V):
    V = isotropic(V)
    N, vol, area = gauge(V)
    g = np.abs(U @ N.T)
    j = g.argmax(1)
    rho = 1/g.max(1)
    s = 1/np.sqrt(E(rho**2))
    V, rho = V*s, rho*s
    N, vol, area = gauge(V)
    nu = N[(np.abs(U @ N.T)).argmax(1)]
    hh = 1/np.linalg.norm(nu, axis=1)                    # support function at the normal of the facet hit by the ray
    sec = rho/hh
    D = E(rho**2*(sec - 1))
    lam = E(rho**5)/E(rho**3)
    r = np.sqrt(.6*lam)
    om = 2*np.sqrt(r*(r + rho))
    A = np.zeros(len(U))
    for t in TT:
        A += 1/np.abs((E1*np.cos(t) + E2*np.sin(t)) @ N.T).max(1)**2/M
    t = A - 1
    y = rho**2 - 1
    Vol = lambda f: E(f*f) - E(f)**2
    J = np.log(E(A**4)) - 4/3*np.log(E(A**3))
    e = E((rho - 1)**2)
    grad = E((r/(r + rho))*rho**2*(sec**2 - 1))
    return dict(D=D, V=area/(4*np.pi) - 1, lam=lam, rmin=rho.min()/np.sqrt(.6*lam), rmax=rho.max()/np.sqrt(2*lam), grad=grad/D,
                poinc=grad/(20*Vol(om) - 14*proj2(om)), om2=proj2(om)/Vol(om), p5=np.sqrt(proj2(rho**5)), tmin=t.min(), tmax=t.max(),
                T2=E(t*t)/((9/64)*E(y*y) + (7/64)*proj2(y)), J=J/(3.2762*E(t*t)), e=e, final=(np.log(1 + D) - 2/3*np.log(E(rho**3)))/J)


if __name__ == '__main__':
    sgn = np.array([(i, j, k) for i in (1, -1) for j in (1, -1) for k in (1, -1)], float)
    octa = np.vstack([np.eye(3), -np.eye(3)])
    cyl = np.array([(np.cos(a), np.sin(a), s) for a in np.arange(60)*2*np.pi/60 for s in (1, -1)])
    cone = np.array([(np.cos(a), np.sin(a), 0) for a in np.arange(60)*2*np.pi/60] + [(0, 0, 1), (0, 0, -1)])
    f = (1 + 5**.5)/2
    ico = np.array([(0, s, t*f) for s in (1, -1) for t in (1, -1)] + [(s, t*f, 0) for s in (1, -1) for t in (1, -1)] + [(t*f, 0, s) for s in (1, -1) for t in (1, -1)])
    for nam, V in (('cube', sgn), ('octahedron', octa), ('icosahedron', ico), ('cylinder', cyl), ('double cone', cone)):
        d = steps(V)
        print('%-12s' % nam, ' '.join('%s %.3f' % (k, v) for k, v in d.items()))
    rng = np.random.default_rng(1)
    R = []
    for i in range(int(sys.argv[1])):
        m = rng.integers(3, 16)
        X = rng.normal(size=(m, 3))
        if rng.random() < .5:
            X /= np.linalg.norm(X, axis=1)[:, None]
        R.append(steps(np.vstack([X, -X])))
    for k in R[0]:
        a = np.array([d[k] for d in R])
        print('%6s  min %.4f  max %.4f' % (k, a.min(), a.max()))
