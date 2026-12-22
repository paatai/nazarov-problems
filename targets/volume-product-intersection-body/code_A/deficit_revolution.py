# Curated by Paata Ivanisvili
"""Quotient D(IK)/D(K) for bodies of revolution in R^3 (no smoothness needed): cylinder, double cone, l_p meridians, random convex meridians."""
import numpy as np
from scipy.optimize import minimize

M = 1500
al = (np.arange(M) + .5)*np.pi/2/M                     # angle from the axis
wt = np.sin(al)*np.pi/2/M                              # weights for averages on S^2 (integral of sin over [0,pi/2] is 1)
T = 1200
tt = (np.arange(T) + .5)*np.pi/2/T
PSI = np.arccos(np.clip(np.sin(al)[:, None]*np.cos(tt)[None], 0, 1))   # angle from the axis on the circle u^perp
fine = np.linspace(0, np.pi/2, 4001)


def quotient(rho):
    r = rho(al)
    A = (rho(PSI.ravel()).reshape(PSI.shape)**2).mean(1)
    # support functions in the meridian plane
    x, z = r*np.sin(al), r*np.cos(al)
    h = np.max(np.sin(al)[:, None]*x[None] + np.cos(al)[:, None]*z[None], axis=1)
    X, Z = A*np.sin(al), A*np.cos(al)
    hI = np.max(np.sin(al)[:, None]*X[None] + np.cos(al)[:, None]*Z[None], axis=1)
    a = lambda f: wt @ f
    dK = -np.log(a(r**3)*a(h**-3.))
    dI = -np.log(a(A**3)*a(hI**-3.))
    return dI, dK


def poly_meridian(P):
    """rho of the convex hull of the meridian points (x,z) >= 0 with the axes reflections"""
    from scipy.spatial import ConvexHull
    Q = np.vstack([P*np.array(s) for s in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
    H = ConvexHull(Q)
    n, c = H.equations[:, :2], -H.equations[:, 2]
    N = n/c[:, None]
    return lambda psi: 1/np.max(np.abs(np.outer(np.sin(psi), N[:, 0])) + np.abs(np.outer(np.cos(psi), N[:, 1])), axis=1)


if __name__ == '__main__':
    lp = lambda p: (lambda psi: (np.sin(psi)**p + np.cos(psi)**p)**(-1/p))
    for nam, f in (('cylinder', lambda s: np.minimum(1/np.maximum(np.sin(s), 1e-12), 1/np.maximum(np.cos(s), 1e-12))),
                   ('double cone', lp(1.)), ('l_1.5', lp(1.5)), ('l_1.9', lp(1.9)), ('l_2.1', lp(2.1)), ('l_3', lp(3.)), ('l_6', lp(6.))):
        dI, dK = quotient(f)
        print('%-12s D(IK) %.5f D(K) %.5f quotient %.4f' % (nam, dI, dK, dI/dK))
    rng = np.random.default_rng(1)
    best = (0, None)
    for t in range(60):
        k = rng.integers(2, 7)
        P = np.abs(rng.normal(size=(k, 2)))
        P = np.vstack([P, [[P[:, 0].max()*rng.uniform(.6, 1.2), 0], [0, P[:, 1].max()*rng.uniform(.6, 1.2)]]])
        dI, dK = quotient(poly_meridian(P))
        if dI/dK > best[0]:
            best = (dI/dK, P, dK)
    print('60 random polygonal meridians: largest quotient %.4f, D(K) %.4f' % (best[0], best[2]))
