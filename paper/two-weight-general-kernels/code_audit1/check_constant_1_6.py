# Curated by Paata Ivanisvili
# Example against the first inequality of (1.6), T <= B_0 (dimension 1, m = 1).
# Copy 1: sigma has atoms 1/2, 1/4, 1/2 at -10, 1, 10; w has N atoms 1/N close to 0; the kernel is eps(x) for y = -10, 10 and
# -eps(x) for y = 1, eps = +-1 alternating. Copy 2: the roles of x and y are exchanged, dilation by M, translation by P.
# Between the copies the kernel is 0. By hand: T >= 2 (4/5)^(1/2), B_0 <= (4/5)^(1/2) + (1/2)^(1/2).
import numpy as np
N, M, P = 100, 100., 1e5
def chi(t):
    t = np.clip(np.asarray(t, float) - 1, 0, 1)
    f = lambda u: np.where(u > 0, np.exp(-1/np.maximum(u, 1e-300)), 0.)
    return f(t)/(f(t) + f(1 - t))
cl = 1e-3*np.arange(N); eps = (-1.)**np.arange(N)
y3 = np.array([-10., 1., 10.]); s3 = np.array([.5, .25, .5]); v3 = np.array([1., -1., 1.])
Y = np.concatenate([y3, P + M*cl]); S = np.concatenate([s3, np.full(N, 1/N)])      # atoms of sigma
X = np.concatenate([cl, P + M*y3]); W = np.concatenate([np.full(N, 1/N), s3])      # atoms of w
K = np.zeros((N + 3, N + 3)); K[:N, :3] = np.outer(eps, v3); K[N:, 3:] = np.outer(v3, eps)
D = np.abs(X[:, None] - Y[None, :])
def globaltest(A, mu, nu):   # sup over intervals Q of the squared norm in L^2(nu) of (integral of A over Q) / mu(Q)
    C = np.concatenate([np.zeros((A.shape[0], 1)), np.cumsum(A*mu, 1)], 1); m = np.concatenate([[0.], np.cumsum(mu)]); best = 0.
    for L in range(1, len(mu) + 1):
        best = max(best, (((C[:, L:] - C[:, :-L])**2*nu[:, None]).sum(0)/(m[L:] - m[:-L])).max())
    return best
def localtest(A, mu, nu, inmu, innu):
    return (((A[:, inmu]*mu[inmu]).sum(1)**2*nu)[innu]).sum()/mu[inmu].sum()
T1 = T2 = B = 0.; arg = None
grid = np.geomspace(.2, 2e4, 70)
for a in grid:
    for b in grid[grid > a]:
        A = K*chi(D/a)*chi(b/D)
        T1 = max(T1, localtest(A, S, W, np.abs(Y) <= 10, np.abs(X) <= 10)**.5)
        T2 = max(T2, localtest(A.T, W, S, np.abs(X - P) <= 10*M, np.abs(Y - P) <= 10*M)**.5)
        v = globaltest(A, S, W)**.5 + globaltest(A.T, W, S)**.5
        if v > B: B, arg = v, (a, b)
print('T   >= %.6f   (2 (4/5)^(1/2) = %.6f)' % (T1 + T2, 2*.8**.5))
print('B_0  = %.6f on the grid, at a = %.3g, b = %.3g   ((4/5)^(1/2) + (1/2)^(1/2) = %.6f)' % (B, *arg, .8**.5 + .5**.5))
print('T / B_0 >= %.4f' % ((T1 + T2)/B))
