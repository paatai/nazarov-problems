# Curated by Paata Ivanisvili
# Theorem 1 for general m through the heat formula (normalization c = 1):
#   U = int_0^infty s^{-1/2} e^{-t^2/4s} u(x,s)^m ds,  P = -U_t, V = -U_x, Q = m(m-1) int g u^{m-2} u_x^2 ds.
# (A) contour identity (1/m) iint F^{1/m-1} Q = oint F^{1/m} dz and sup p/P^{1/m} for m = 3, 4, 6.
# (B) adversarial maximization of  int_I f log(e+f/<f>) / ( int_{I*} |V(x,0)|^{1/m} + 0.05 int f )  for m = 2,3,5,8
#     over step functions with N cells on I* = (-2,2); V(x,0) = m(m-1)*const*R^{(1)}(f,...,f).
import sys
import numpy as np
from scipy.special import erf
from scipy.optimize import minimize
np.seterr(all='ignore')

tau = np.linspace(np.log(1e-9), np.log(1e7), 420)
S = np.exp(tau); WS = S*(tau[1] - tau[0])


def heat_mats(X, e):
    """u(x,s) = E[x,s,cell] c, u_x(x,s) = Ex[x,s,cell] c"""
    r = 2*np.sqrt(S)[None, :, None]
    z = (X[:, None, None] - e[None, None, :])/r
    G = 0.5*erf(z); g = np.exp(-z*z)/(np.sqrt(np.pi)*r)
    return G[:, :, :-1] - G[:, :, 1:], g[:, :, :-1] - g[:, :, 1:]


def fields(c, e, xs, t, m):
    E, Ex = heat_mats(xs, e)
    u = E @ c; ux = Ex @ c
    g = S**-0.5*np.exp(-t*t/(4*S))
    P = (u**m*g*t/(2*S)) @ WS
    V = -(m*u**(m - 1)*ux*g) @ WS
    Q = (m*(m - 1)*u**(m - 2)*ux**2*g) @ WS
    p = np.zeros(len(xs))
    for i, ci in enumerate(c):
        p += ci*(np.arctan((e[i + 1] - xs)/t) - np.arctan((e[i] - xs)/t))/np.pi
    return P, V, Q, p


def partA():
    for m in (3, 4, 6):
        for name, c, e in (('one block', np.array([1.0]), np.array([-0.5, 0.5])),
                           ('three blocks', np.array([2.0, 0, 0.3, 0, 1.5]), np.array([-1, -0.8, 0.1, 0.4, 0.7, 1.0]))):
            c = c/np.sum(c*np.diff(e))
            eps = 5e-3
            xs = np.linspace(-1.5, 1.5, 601); ts = np.exp(np.linspace(np.log(eps), np.log(2), 141))
            R = [fields(c, e, xs, t, m) for t in ts]
            P, V, Q, p = [np.array([r[i] for r in R]) for i in range(4)]
            F = P + 1j*V; G = F**(1/m)
            I = lambda A: np.trapezoid(np.trapezoid(A, xs, axis=1), ts)
            lhs = I(F**(1/m - 1)*Q)/m
            con = np.trapezoid(G[0], xs) - np.trapezoid(G[-1], xs) + 1j*(np.trapezoid(G[:, -1], ts) - np.trapezoid(G[:, 0], ts))
            print('m=%d %-12s identity: lhs=%s contour=%s | min Q=%.1e sup p/P^(1/m)=%.3f' % (m, name, np.round(lhs, 4), np.round(con, 4), Q.min(), (p/P**(1/m)).max()), flush=True)


def partB(m, N, th=0.05, trials=8, sub=4, seed=0):
    rng = np.random.default_rng(seed)
    e = np.linspace(-2, 2, N + 1); h = 4/N
    gl, wg = np.polynomial.legendre.leggauss(sub)
    X = (e[:-1, None] + h*(gl + 1)/2).ravel(); W = np.tile(wg*h/2, N)
    sel = slice(0, len(S), 3)
    E, Ex = heat_mats(X, e); E = E[:, sel]; Ex = Ex[:, sel]
    w = (S**-0.5*WS)[sel]*3
    mask = np.zeros(N, bool); mask[N//4:3*N//4] = True

    def val(z):
        c = np.exp(z - z.max()); c = c/(h*c.sum())
        u = np.maximum(E @ c, 0); ux = Ex @ c
        V = (m*u**(m - 1)*ux) @ w
        a = np.sqrt(V*V + 1e-14)
        I1 = W @ a**(1/m)
        lg = np.log(np.e + 4*c)
        num = h*(c*lg)[mask].sum(); den = I1 + th
        co = (W*(1/m)*a**(1/m - 2)*V)[:, None]*w[None, :]
        um2 = u**(m - 2)
        gI = np.einsum('qs,qsi->i', co*m*(m - 1)*um2*ux, E) + np.einsum('qs,qsi->i', co*m*um2*u, Ex)
        gn = np.where(mask, h*(lg + 4*c/(np.e + 4*c)), 0)
        g = (gn*den - num*gI)/den**2
        return -num/den, -c*(g - h*(g @ c)), num, I1
    best = None
    xm = (e[:-1] + e[1:])/2
    for tr in range(trials):
        k = tr % 4
        if k == 0: z0 = 2*rng.normal(size=N)
        elif k == 1: z0 = -((xm - rng.uniform(-1, 1))/0.15)**2
        elif k == 2: z0 = 3*np.sin(2*np.pi*xm*rng.integers(1, 4)) + rng.normal(size=N)
        else: z0 = np.where(np.arange(N) % 4 < 2, 4., 0.) + np.where(np.arange(N) % 16 < 8, 3., 0.) + .1*rng.normal(size=N)
        res = minimize(lambda z: val(z)[:2], z0, jac=True, method='L-BFGS-B', bounds=[(-60, 60)]*N, options=dict(maxiter=200))
        if best is None or -res.fun > best[0]:
            v = val(res.x); c = np.exp(res.x - res.x.max()); c /= h*c.sum()
            best = (-res.fun, v[2], v[3], k, np.sort(c*h)[::-1][:4])
    print('m=%d N=%3d max quotient=%.4f entropy term=%.3f int|V|^{1/m}=%.3f start=%d largest cell masses %s'
          % (m, N, best[0], best[1], best[2], best[3], np.round(best[4], 3)), flush=True)


if __name__ == '__main__':
    partA()
    for m in (2, 3, 5, 8):
        for N in (16, 32, 64):
            partB(m, N)
