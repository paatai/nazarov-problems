# Curated by Paata Ivanisvili
"""n*J(K), J = log E a^(n+1) - ((n+1)/n) log E a^n, a = section function, for isotropic test bodies (floating point, Monte Carlo over directions u).
cube: a(u) ~ int prod sinc(u_i t) dt;  cross-polytope: a(u) ~ int prod 1/(1+u_i^2 t^2) dt;  bodies of revolution: one-dimensional integrals."""
import numpy as np

rng = np.random.default_rng(0)


def J_of(a, w, n):
    a = a/(w @ a)
    return np.log(w @ a**(n + 1)) - (n + 1)/n*np.log(w @ a**n), w @ (a - 1)**2, a.max()


def product_body(n, kind, M=40000):
    U = rng.normal(size=(M, n))
    U /= np.linalg.norm(U, axis=1)[:, None]
    x, w = np.polynomial.legendre.leggauss(400)
    if kind == 'cube':
        t = (x + 1)/2*60*1.0
        A = np.zeros(M)
        for tt, ww in zip(t, w):
            A += ww*np.prod(np.sinc(U*tt/np.pi), axis=1)
    else:
        s = (x + 1)/2*np.pi/2                       # t = tan s
        A = np.zeros(M)
        for ss, ww in zip(s, w):
            t = np.tan(ss)
            A += ww/np.cos(ss)**2*np.exp(-np.log1p((U*t)**2).sum(1))
    return J_of(A, np.full(M, 1/M), n)


def revolution(n, prof, N=1200):
    """prof(s) >= 0 concave on [-1,1]: radius of the slice at height s.  Stretch the axis until isotropic."""
    from scipy.optimize import brentq
    s = (np.arange(4000) + .5)/4000
    r = prof(s)
    iso = lambda H: H*H*np.sum(s*s*r**(n - 1)) - np.sum(r**(n + 1))/(n + 1)
    H = brentq(iso, .01, 50)
    # radial function
    psi = (np.arange(N) + .5)*np.pi/2/N             # angle from the axis
    ang = np.arctan2(r, H*s)
    x = np.concatenate([[1.], s[::-1], [0.]])
    rr = np.concatenate([[0. if prof(np.array([1.]))[0] < 1e-9 else prof(np.array([1.]))[0]], r[::-1], [prof(np.array([0.]))[0]]])
    an = np.arctan2(rr, H*x)
    pts_x, pts_y = rr, H*x
    # rho(psi) as the intersection of the ray with the meridian (polygon)
    P = np.array([pts_x, pts_y]).T
    if rr[0] > 0:
        P = np.vstack([[0, H], P])
        an = np.concatenate([[0.], an])
    i = np.clip(np.searchsorted(an, psi) - 1, 0, len(an) - 2)
    p, q = P[i], P[i + 1]
    d = np.array([np.sin(psi), np.cos(psi)]).T
    e = q - p
    rho = (p[:, 0]*e[:, 1] - p[:, 1]*e[:, 0])/(d[:, 0]*e[:, 1] - d[:, 1]*e[:, 0])
    z = rho**(n - 1)
    w = np.sin(psi)**(n - 2)
    w /= w.sum()
    # section with normal at angle t from the axis: cos(psi) = sin t * c, c = first coordinate on S^{n-2}
    th = (np.arange(600) + .5)*np.pi/600
    wt = np.sin(th)**(n - 3)
    wt /= wt.sum()
    C = np.sin(psi)[:, None]*np.abs(np.cos(th))[None]
    A = np.interp(np.arccos(C.ravel()), psi, z).reshape(C.shape) @ wt
    return J_of(A, w, n)


if __name__ == '__main__':
    print('  n   cube            cross-polytope   double cone     cylinder        (n J, and n(n+1)/2 Var a)')
    for n in (4, 5, 6, 7, 8, 10, 12, 15, 20, 30, 50):
        out = []
        for k in ('cube', 'cross'):
            J, v, m = product_body(n, k, 40000 if n < 30 else 20000)
            out.append('%.4f %.4f' % (n*J, n*(n + 1)/2*v))
        for f in (lambda s: 1 - s, lambda s: np.ones_like(s)):
            J, v, m = revolution(n, f)
            out.append('%.4f %.4f' % (n*J, n*(n + 1)/2*v))
        print('%3d   ' % n + '   '.join(out), flush=True)
