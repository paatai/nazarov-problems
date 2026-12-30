# Curated by Paata Ivanisvili
# Hostile audit of Theorem 5(b): <C>=<C^2> and <tr C>=s, tested on self-similar sets (not only for symmetric ones).
# The random measure is the zoom of the self-similar probability measure mu at a mu-random point and a
# log-uniform scale (one period of the scales, far below the diameter).  By (ii) of the text the average
# <Psi> is int dr/r int Psi(x,r) (G_r*mu)(x)dx / int dr/r int (G_r*mu)(x)dx.
import numpy as np
def cantor(maps, weights, n):
    d = maps[0][1].shape[0]
    P = np.zeros((1, d)); W = np.ones(1)
    for _ in range(n):
        P = np.concatenate([lam*P @ R.T+b for (lam, b, R) in maps]); W = np.concatenate([w*W for w in weights])
    return P, W
def average(P, W, r0, period, nr, step):
    d = P.shape[1]; tot = 0; C1 = np.zeros((d, d)); C2 = np.zeros((d, d))
    for k in range(nr):
        r = r0*period**((k+0.5)/nr)
        cells = {}
        # grid of points x with spacing step*r within 7r of the support
        key = np.unique(np.floor(P/r).astype(int), axis=0)
        off = np.array(np.meshgrid(*[np.arange(-7, 8)]*d, indexing='ij')).reshape(d, -1).T
        key = np.unique((key[:, None, :]+off[None, :, :]).reshape(-1, d), axis=0)
        sub = (np.arange(int(1/step))+0.5)*step
        sub = np.array(np.meshgrid(*[sub]*d, indexing='ij')).reshape(d, -1).T
        for i in range(0, len(key), 200):
            X = ((key[i:i+200, None, :]+sub[None, :, :]).reshape(-1, d))*r
            lo, hi = X.min(0)-12*r, X.max(0)+12*r
            sel = np.all((P >= lo) & (P <= hi), axis=1)
            Y, w = P[sel], W[sel]
            D = (Y[None, :, :]-X[:, None, :])/r
            E = w*np.exp(-0.5*(D**2).sum(2))
            F = E.sum(1); ok = F > 1e-200
            D, E, F = D[ok], E[ok], F[ok]
            m = np.einsum('ij,ijk->ik', E, D)/F[:, None]
            S = np.einsum('ij,ijk,ijl->ikl', E, D, D)/F[:, None, None]-m[:, :, None]*m[:, None, :]
            tot += F.sum(); C1 += np.einsum('i,ikl->kl', F, S); C2 += np.einsum('i,ikl,ilm->km', F, S, S)
    return C1/tot, C2/tot
I1 = np.eye(1)
b = lambda *v: np.array(v, float)
print('d=1, middle thirds, s=%.6f' % (np.log(2)/np.log(3)))
P, W = cantor([(1/3, b(0.), I1), (1/3, b(2/3), I1)], [0.5, 0.5], 12)
for r0 in (3.0**-5, 3.0**-6):
    c1, c2 = average(P, W, r0, 3.0, 24, 0.1); print(' r0=3^%d <C>=%.6f <C^2>=%.6f' % (round(np.log(r0)/np.log(3)), c1[0, 0], c2[0, 0]))
print('d=2, three maps with ratio 0.3, not symmetric, s=%.6f' % (np.log(3)/-np.log(0.3)))
R = np.eye(2)
P, W = cantor([(0.3, b(0., 0.), R), (0.3, b(0.7, 0.1), R), (0.3, b(0.5, 0.7), R)], [1/3]*3, 8)
for r0 in (0.3**4, 0.3**5):
    c1, c2 = average(P, W, r0, 1/0.3, 10, 0.25)
    print(' r0=%.5f <C>=' % r0, np.round(c1.ravel(), 5), ' <C^2>=', np.round(c2.ravel(), 5), ' tr<C>=%.6f' % np.trace(c1))
