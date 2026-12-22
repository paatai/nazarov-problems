"""Choice of a K_1 that is good for numerics.  A = a' = sum alpha_k T_{2k}(y) (k=0..K), maximize g=-A'(y0) under
(A-Abar) = (A-Abar)' = 0 at y0,  Abar-A >= c0 (z-y0)^2 (z >= y0),  |a-yA| <= 1, |a-yA+(1-y^2)A'| <= 1  (so p,q in 1 +- eps)."""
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


def choose(d, y0, K, c0, ny=140, nz=50, nice=None):
    m = (d-2)/2; t, w = roots_jacobi(60, m-1, m-1); w = w/w.sum()
    a, A, dA, I, d2A = basis(K)
    f = lambda z: np.array([w@A(zz*t)-A(np.array([zz]))[0] for zz in z])           # Abar - A
    df = lambda z: np.array([(w*t)@dA(zz*t)-dA(np.array([zz]))[0] for zz in z])
    y00 = np.array([y0]); z = y0+(1-y0)*np.linspace(0, 1, nz)[1:]; y = np.sin(np.linspace(0, np.pi/2, ny))
    pp = a(y)-y[:, None]*A(y); qq = pp+(1-y*y)[:, None]*dA(y)
    Aub = [-f(z), pp, -pp, qq, -qq]; bub = [-c0*(z-y0)**2, np.ones(4*ny)]
    c2 = .5*((w*t*t)@d2A(y0*t)-d2A(np.array([y0]))[0])            # (Abar-A)''(y0)/2
    Aub.append(-c2[None, :]); bub.append([-c0])
    if nice:      # smooth E on (y0,1): 0 <= -m A'(z)(z-y0)^2 <= nice (1-y0) (Abar-A)(z), so that |E'/E - 1/z| <= nice (1-y0)/(z-y0)^2
        Aub += [-m*dA(z)*((z-y0)**2)[:, None]-nice*(1-y0)*f(z), dA(z), -m*dA(y00)-nice*(1-y0)*c2[None, :]]; bub += [np.zeros(len(z)), np.zeros(len(z)), np.zeros(1)]
    r = linprog(dA(y00)[0], A_ub=np.vstack(Aub), b_ub=np.concatenate(bub),
                A_eq=np.vstack([f(y00), df(y00)]), b_eq=np.zeros(2), bounds=[(None, None)]*(K+1), method='highs')
    if r.x is None: raise ValueError('infeasible')
    ac = np.zeros(2*K+2)
    for k in range(K+1): ac[:len(I[k])] += r.x[k]*I[k]
    return ac, -r.fun


if __name__ == '__main__':
    for d in (3, 5, 6):
        for y0 in (.5, .6, .7):
            for K in (10, 14, 18):
                for nice in (.7, 1.5):
                    try: print(d, y0, K, nice, 'g=%.4f' % choose(d, y0, K, .05, nice=nice)[1], flush=True)
                    except Exception as e: print(d, y0, K, nice, e)
