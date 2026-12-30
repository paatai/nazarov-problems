# Curated by Paata Ivanisvili
# Is porosity needed in Theorem 3?  Search for a counterexample to the n = 2 analogue of Theorem 1:
#   maximize  int_I f log(e+f/<f>_{I*}) / ( int_{I*} |grad U_f|^{1/m} + theta int f ),   I = [-1,1]^2, I* = [-2,2]^2,
# over step functions f >= 0 on an N x N grid;  U_f = int s^{-1/2} (e^{s Laplace} f)^m ds, grad U_f = const T(f).
# A counterexample would need a quotient that grows without bound, with maximizers that are not point masses.
import sys
import numpy as np
from scipy.special import erf
from scipy.optimize import minimize
np.seterr(all='ignore')

tau = np.linspace(np.log(1e-6), np.log(1e5), 110)
S = np.exp(tau); WS = S*(tau[1] - tau[0])*S**-0.5


def setup(N, sub=2):
    e = np.linspace(-2, 2, N + 1); h = 4/N
    gl, wg = np.polynomial.legendre.leggauss(sub)
    X = (e[:-1, None] + h*(gl + 1)/2).ravel(); W = np.tile(wg*h/2, N)
    r = 2*np.sqrt(S)[:, None, None]
    z = (X[None, :, None] - e[None, None, :])/r
    G = 0.5*erf(z); g = np.exp(-z*z)/(np.sqrt(np.pi)*r)
    return e, h, X, W, G[..., :-1] - G[..., 1:], g[..., :-1] - g[..., 1:]


def functional(z, N, h, W, E, D, m, th, mask):
    c = np.exp(z - z.max()); c = c/(h*h*c.sum()); C = c.reshape(N, N)
    Et = E.transpose(0, 2, 1); Dt = D.transpose(0, 2, 1)
    EC = E @ C
    u = np.maximum(EC @ Et, 0); u1 = (D @ C) @ Et; u2 = EC @ Dt
    um2 = u**(m - 2) if m > 2 else np.ones_like(u)
    um1 = um2*u
    V1 = np.einsum('s,sqr->qr', WS, m*um1*u1); V2 = np.einsum('s,sqr->qr', WS, m*um1*u2)
    a = np.sqrt(V1**2 + V2**2 + 1e-14)
    W2 = np.outer(W, W)
    I1 = (W2*a**(1/m)).sum()
    lg = np.log(np.e + 16*c)
    num = h*h*(c*lg)[mask].sum(); den = I1 + th
    k = W2*(1/m)*a**(1/m - 2)
    B = WS[:, None, None]*(m*(m - 1)*um2*(k*V1*u1 + k*V2*u2))
    B1 = WS[:, None, None]*m*um1*(k*V1); B2 = WS[:, None, None]*m*um1*(k*V2)
    gI = (Et @ B @ E + Dt @ B1 @ E + Et @ B2 @ D).sum(0).ravel()
    gn = np.where(mask, h*h*(lg + 16*c/(np.e + 16*c)), 0)
    g = (gn*den - num*gI)/den**2
    return -num/den, -c*(g - h*h*(g @ c)), num, I1, c*h*h


if __name__ == '__main__':
    th = 0.05
    for m in (2, 4, 8):
        for N in (8, 16, 32):
            e, h, X, W, E, D = setup(N)
            i = np.arange(N); mk = (i >= N//4) & (i < 3*N//4); mask = np.outer(mk, mk).ravel()
            rng = np.random.default_rng(5); best = None; info = []
            I, J = np.meshgrid(i, i, indexing='ij')
            starts = [2*rng.normal(size=N*N), 4.*((I + J) % 2).ravel(), 4.*(((I//2) + (J//2)) % 2).ravel() + rng.normal(size=N*N),
                      4.*(I % 2).ravel() + .3*rng.normal(size=N*N), 5.*(((I % 4) < 1) & ((J % 4) < 1)).ravel() + .3*rng.normal(size=N*N)]
            for k, z0 in enumerate(starts):
                f0 = functional(z0, N, h, W, E, D, m, th, mask)
                res = minimize(lambda z: functional(z, N, h, W, E, D, m, th, mask)[:2], z0, jac=True, method='L-BFGS-B',
                               bounds=[(-50, 50)]*(N*N), options=dict(maxiter=150))
                info.append('%.3f->%.3f' % (-f0[0], -res.fun))
                if best is None or -res.fun > best[0]:
                    v = functional(res.x, N, h, W, E, D, m, th, mask); best = (-res.fun, v[2], v[3], k, np.sort(v[4])[::-1][:4])
            pm = -np.inf*np.ones(N*N)
            z = np.full(N*N, -50.); z[(N//2)*N + N//2] = 50.
            v = functional(z, N, h, W, E, D, m, th, mask)
            print('m=%d N=%2d max=%.4f (entropy %.3f, int %.3f) start %d top masses %s | point mass %.4f | starts %s'
                  % (m, N, best[0], best[1], best[2], best[3], np.round(best[4], 3), -v[0], ' '.join(info)), flush=True)
