# Curated by Paata Ivanisvili
# Convergence of the two sides of the change of variables in 3.3 for the gauge N^4 = x1^4+x2^4+x3^4+|x|^4/2 (floating point, vectorized Newton).
import numpy as np
N = lambda X: (np.sum(X**4, -1) + .5*np.sum(X*X, -1)**2)**.25
def G(X): return (X**3 + .5*np.sum(X*X, -1)[:, None]*X)/(N(X)**3)[:, None]
def H(X):                                             # Hessian of N
    n = N(X)[:, None, None]; g = G(X); q = np.sum(X*X, -1)[:, None, None]; I = np.eye(3)
    return (3*X[:, :, None]**2*I + .5*q*I + X[:, :, None]*X[:, None, :])/n**3 - 3*g[:, :, None]*g[:, None, :]/n
for m in (24, 40, 80, 160):
    z, gw = np.polynomial.legendre.leggauss(m); ph = (np.arange(2*m) + .5)*np.pi/m; Z, P = np.meshgrid(z, ph, indexing='ij'); s = np.sqrt(1 - Z*Z)
    S = np.stack([s*np.cos(P), s*np.sin(P), Z], -1).reshape(-1, 3); W = np.repeat(gw/2, 2*m)/(2*m)
    r = 1/N(S); h = 1/np.linalg.norm(G(S), axis=1); left = np.sum(W*4*r**4*((r/h)**2 - 1))
    X = S/N(S)[:, None]
    for _ in range(200):                              # maximize <x,u> on N = 1: solve grad N(x) = u/<x,u>, N = 1 (damped Newton on x -> grad(N^2/2) = u/h)
        F = N(X)[:, None]*G(X) - S/np.sum(X*S, 1)[:, None]; hu = np.sum(X*S, 1)
        J = N(X)[:, None, None]*H(X) + G(X)[:, :, None]*G(X)[:, None, :] + S[:, :, None]*S[:, None, :]/hu[:, None, None]**2
        X = X - np.linalg.solve(J, F[:, :, None])[:, :, 0]
        if np.abs(F).max() < 1e-13: break
    X /= N(X)[:, None]; hu = np.sum(X*S, 1); g = G(X); K = np.zeros((len(X), 4, 4)); K[:, :3, :3] = H(X); K[:, :3, 3] = g; K[:, 3, :3] = g
    f = np.sum(g*g, 1)**2/(-np.linalg.det(K)); x2 = np.sum(X*X, 1); right = np.sum(W*4*np.sqrt(x2)*hu*(x2/hu**2 - 1)*f)
    print('grid %3d x %3d: E_w %.8f  E_u %.8f   volume: %.8f %.8f   residual %.0e' % (m, 2*m, left, right, np.sum(W*r**3), np.sum(W*f*hu), np.abs(F).max()))
