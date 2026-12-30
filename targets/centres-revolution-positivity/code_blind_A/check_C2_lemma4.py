# Curated by Paata Ivanisvili
# Numerical test of Lemma 4 of C2 (evidence only), n = 3, m = 2:  |Pi| <= C eps^2 / V  for deep kappa, for very different sets Theta
# (caps, thin rings, thin strips, two patches, random clouds of small discs).  Also |K| >= d^2 V / (8n).
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(2)
r = .45
def sph(a):                                  # tangent coordinates -> sphere
    return np.c_[a, np.sqrt(1 - (a ** 2).sum(1))]
def sample(kind, N=60000):
    R = .012
    a = (rng.random((N, 2)) * 2 - 1) * R
    q = np.hypot(*a.T)
    if kind == 'cap': k = q < R
    if kind == 'ring': k = (q < R) & (q > R * .97)
    if kind == 'strip': k = np.abs(a[:, 1]) < R * .02
    if kind == 'arc': k = np.abs(q - R * .9) < R * .02; k &= a[:, 0] > .5 * R
    if kind == 'two': k = np.hypot(a[:, 0] - .9 * R, a[:, 1]) < .1 * R; k |= np.hypot(a[:, 0] + .9 * R, a[:, 1]) < .1 * R
    if kind == 'cloud':
        c = (rng.random((6, 2)) * 2 - 1) * R * .9; k = np.zeros(N, bool)
        for u in c: k |= np.hypot(*(a - u).T) < .04 * R
    V = k.mean() * (2 * R) ** 2
    if k.sum() < 50: return sample(kind, 10 * N)
    b = a[k]; b = b[rng.choice(len(b), min(len(b), 300), replace=False)]   # a finite subset (its hull is smaller: conservative)
    return sph(b), V
def cen(P):
    H = ConvexHull(P); p0 = P[H.vertices].mean(0); T = P[H.simplices]
    v = np.abs(np.linalg.det(T - p0)) / 6; c = ((T.sum(1) + p0) / 4 * v[:, None]).sum(0) / v.sum()
    return P[H.vertices], c, H.volume
for kind in ('cap', 'ring', 'strip', 'arc', 'two', 'cloud'):
    P, V = sample(kind); E, c, vol = cen(P)
    d = np.sqrt(((E[:, None] - E[None]) ** 2).sum(-1).max())
    worst = 0
    for tr in range(8):
        k1 = rng.dirichlet(np.full(min(len(E), 12), .3)) @ E[rng.choice(len(E), min(len(E), 12), replace=False)]
        ka = c + .5 * (k1 - c); nk = np.linalg.norm(ka); p = ka / nk
        e1 = np.linalg.svd(p[None])[2][1:]
        for eps in (1e-4 * d, 1e-5 * d, 1e-3 * d * d):
            # adaptive box in tangent coordinates: |Y_T . w_T| <= C eps
            S = 1.
            W = (E - c) @ e1.T; cov = np.linalg.svd(W - W.mean(0), full_matrices=False)
            half = np.minimum(40 * eps / (cov[1] / np.sqrt(len(W)) + 1e-300), .05)
            t = (rng.random((8000, 2)) * 2 - 1) * half
            YT = t @ cov[2] @ e1
            y2 = (YT ** 2).sum(1); rho = r * nk
            ok = y2 < .05 ** 2; h = rho - np.sqrt(np.maximum(rho ** 2 - y2, 0))
            Y = YT - h[:, None] * p                      # on the sphere |Y|^2 + 2 r Y.kappa = 0
            s = (Y @ (ka[None] - E).T).max(1)
            meas = (ok & (s <= eps)).mean() * 4 * half.prod()
            worst = max(worst, meas * V / eps ** 2)
    print('%-6s V=%.2e diam=%.3f  |K|/(d^2 V/24) = %.2f   max |Pi| V / eps^2 = %.1f' % (kind, V, d, vol / (d * d * V / 24), worst), flush=True)
