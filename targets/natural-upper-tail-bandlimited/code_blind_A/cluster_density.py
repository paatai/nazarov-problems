"""Curated by Paata Ivanisvili.
Evidence only (no proof): Lemma 2.5 of blind_reconstruction_A.md in the plane.
Field: stationary, spectral density = indicator of the unit disc, covariance K(x) = 2 J_1(|x|)/|x|.
Data at each point: (F, d1 F, d2 F).  Two clusters of k points each in unit squares at distance d.
(1) loss  = 1/2 [log det G1 + log det G2 - log det G12] >= 0 is the extra log-density caused by the
    other cluster.  The lemma says that it is bounded for d >= K, uniformly in how close the points
    inside the clusters are ('scale' multiplies the cluster diameter).
(2) ratio = (-1/2 log det G1) / (3 * sum_{z} [1 + 2 sum_{z'} log(C/|z-z'|)]), with C = 6: at most 1 if the
    bound of the lemma holds with that constant.
"""
import random
import mpmath as mp
mp.mp.dps = 120

def phis(r):
    if r == 0:
        return mp.mpf(1), -mp.mpf(1)/8, mp.mpf(1)/96
    return 2*mp.besselj(1, r)/r, -mp.besselj(2, r)/r**2, mp.besselj(3, r)/(2*r**3)

def block(x, y):
    d = (x[0]-y[0], x[1]-y[1])
    p0, p1, p2 = phis(mp.sqrt(d[0]**2+d[1]**2))
    g = [2*d[0]*p1, 2*d[1]*p1]
    h = [[2*p1*(i == j)+4*d[i]*d[j]*p2 for j in range(2)] for i in range(2)]
    return [[p0, -g[0], -g[1]], [g[0], -h[0][0], -h[0][1]], [g[1], -h[1][0], -h[1][1]]]

def gram(pts):
    n = len(pts)
    G = mp.matrix(3*n, 3*n)
    for a in range(n):
        for b in range(n):
            B = block(pts[a], pts[b])
            for i in range(3):
                for j in range(3):
                    G[3*a+i, 3*b+j] = B[i][j]
    return G

def logdet(pts):
    L = mp.cholesky(gram(pts))
    return 2*mp.fsum(mp.log(L[i, i]) for i in range(L.rows))

def cluster(k, scale, centre, rng):
    return [(centre+scale*(mp.mpf(rng.random())-0.5), scale*(mp.mpf(rng.random())-0.5)) for _ in range(k)]

rng = random.Random(5)
print(" k  scale     d     loss      -1/2 logdet G1   ratio")
for k in (2, 3, 4):
    for scale in ('1', '1e-2', '1e-5'):
        sc = mp.mpf(scale)
        A = cluster(k, sc, mp.mpf(0), rng)
        B0 = cluster(k, sc, mp.mpf(0), rng)
        la, lb = logdet(A), logdet(B0)
        bound = 3*mp.fsum(1+2*mp.fsum(mp.log(6/mp.hypot(p[0]-q[0], p[1]-q[1])) for q in A if q is not p) for p in A)
        for d in (4, 8, 16, 32):
            B = [(p[0]+d, p[1]) for p in B0]
            loss = (la+lb-logdet(A+B))/2
            print("%2d  %5s  %4d  %9.5f   %12.3f   %8.3f" % (k, scale, d, loss, -la/2, (-la/2)/bound))
