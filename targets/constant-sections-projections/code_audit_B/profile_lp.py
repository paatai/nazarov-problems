"""Choice of a K_1 that is good for numerics.  A = a' = sum alpha_k T_{2k}(y) (k=0..K); delta = Abar-A.  Maximize g=-A'(y0) under
delta = delta' = 0 at y0;  c0 (z-y0)^2 <= delta(z) <= (1+b) c0 (z-y0)^2 on [y0,1] (c0 is a variable; the same for delta''(y0)/2);
0 <= -m A'(z)(z-y0)^2 <= nice (1-y0) delta(z);   |a-yA| <= 1, |a-yA+(1-y^2)A'| <= 1  (so p,q in 1 +- eps)."""
import numpy as np
from scipy.optimize import linprog
from scipy.special import roots_jacobi
from numpy.polynomial import chebyshev as C


def basis(K):
    E = [np.eye(2*K+1)[2*k] for k in range(K+1)]
    I = [C.chebint(e, lbnd=0) for e in E]; D = [C.chebder(e) if k else np.zeros(1) for k, e in enumerate(E)]
    D2 = [C.chebder(e, 2) if k else np.zeros(1) for k, e in enumerate(E)]
    ev = lambda L: (lambda y: np.array([C.chebval(np.asarray(y, float), e) for e in L]).T)
    return ev(I), ev(E), ev(D), I, ev(D2)


def choose(d, y0, K, b=4., nice=1., ny=140, nz=70):
    """returns the Chebyshev coefficients of a, g, and c2 = delta''(y0)/2"""
    m = (d-2)/2; t, w = roots_jacobi(60, m-1, m-1); w = w/w.sum()
    a, A, dA, I, d2A = basis(K); y00 = np.array([y0])
    f = lambda z: np.array([w@A(zz*t)-A(np.array([zz]))[0] for zz in z])           # delta
    df = np.array([(w*t)@dA(y0*t)-dA(y00)[0]]); c2 = .5*((w*t*t)@d2A(y0*t)-d2A(y00)[0])[None, :]
    z = y0+(1-y0)*np.linspace(0, 1, nz)[1:]; y = np.sin(np.linspace(0, np.pi/2, ny)); sq = ((z-y0)**2)[:, None]
    pp = a(y)-y[:, None]*A(y); qq = pp+(1-y*y)[:, None]*dA(y); fz = f(z); o = lambda n: np.zeros((n, 1)); on = np.ones((1, 1))
    rows = [(-fz, sq), (fz, -(1+b)*sq), (-c2, on), (c2, -(1+b)*on), (-m*dA(z)*sq-nice*(1-y0)*fz, o(len(z))), (dA(z), o(len(z))),
            (-m*dA(y00)-nice*(1-y0)*c2, o(1))]
    Aub = np.vstack([np.hstack(r) for r in rows]+[np.hstack([s*M, o(ny)]) for M in (pp, qq) for s in (1, -1)])
    bub = np.concatenate([np.zeros(len(Aub)-4*ny), np.ones(4*ny)])
    r = linprog(np.append(dA(y00)[0], 0), A_ub=Aub, b_ub=bub, A_eq=np.vstack([np.append(f(y00)[0], 0), np.append(df[0], 0)]), b_eq=np.zeros(2),
                bounds=[(None, None)]*(K+1)+[(0, None)], method='highs')
    if r.x is None: raise ValueError('infeasible')
    ac = np.zeros(2*K+2)
    for k in range(K+1): ac[:len(I[k])] += r.x[k]*I[k]
    return ac, -r.fun, (c2[0]@r.x[:-1])


if __name__ == '__main__':
    for d in (3, 6):
        for y0 in (.4, .5, .6, .7):
            for K in (10, 14, 18):
                for b, nice in ((3, 1.), (8, 1.), (8, 2.)):
                    try: r = choose(d, y0, K, b, nice); print('d=%d y0=%.1f K=%d b=%g nice=%g g=%.4f c2=%.3f kappa0=%.2f' % (d, y0, K, b, nice, r[1], r[2], (d-2)/2*r[1]/r[2]/(1-y0)), flush=True)
                    except Exception as e: print(d, y0, K, b, nice, e)
