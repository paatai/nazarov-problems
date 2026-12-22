# Curated by Paata Ivanisvili
"""Hostile numerical test of Lemmas 4.2 and 6.2 of constructor_A.md: averages of a local observable of scale l over a region of width beta
have variance <= C (l/beta) Var X, with C independent of l and beta. Evidence only.

Observable X(w): length of the part of {F=0} in B(w,2l) made of points x such that the arc of {F=0} from x to its first exit from B(x,l) (one fixed
orientation) is kappa-straight, |x-z|+|z-y| <= (1+kappa^2)|x-y|, kappa=0.25, has length <= 1.3 l and direction within 0.35 of theta. These are the
arcs that form parallel bundles. The region is a rectangle with sides 4 beta (direction theta) x beta, as T_theta in Lemma 6.2 (Gaussian weights).
Printed: V = Var(average of X)/Var X and V*beta/l, which must stay bounded; also the relative fluctuation Var(average)/(E X)^2.
Run: nice -n 10 python3 check_decorrelation.py [samples] > check_decorrelation.out"""
import sys
import numpy as np
import contourpy
from scipy.ndimage import gaussian_filter1d, uniform_filter1d
from scipy import fft as sfft

rng = np.random.default_rng(462)
H, n = 0.5, 2000
SIZE = n * H
K2, SEC = 0.25 ** 2, 0.35


def rpw():
    L = SIZE * 1.4143
    M = int(0.62 * L) + 60
    th = np.pi * (np.arange(M) + rng.uniform()) / M
    z = (rng.normal(size=M) + 1j * rng.normal(size=M)) / np.sqrt(M)
    x = np.arange(n) * H
    A = np.exp(1j * np.outer(x, np.cos(th))) * z
    B = np.exp(1j * np.outer(x, np.sin(th)))
    return A.real @ B.real.T - A.imag @ B.imag.T


def resample(P, h=0.5):
    d = np.hypot(*np.diff(P, axis=0).T)
    s = np.concatenate([[0], np.cumsum(d)])
    m = int(s[-1] / h)
    if m < 4: return None
    t = np.arange(m + 1) * h
    return np.stack([np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])], 1)


def marks(P, l, h=0.5):
    """angle of the arc from each vertex to its first exit from B(x,l) if that arc is straight, else nan"""
    m = len(P); K = int(1.3 * l / h)
    ang = np.full(m, np.nan)
    if m <= K + 1: return ang
    a = np.arange(m - K)
    done = np.zeros(m - K, bool); ex = np.zeros(m - K, int)
    for k in range(1, K + 1):
        d = np.hypot(*(P[a + k] - P[a]).T)
        new = (~done) & (d >= l)
        ex[new] = k; done |= new
    ok = done.copy()
    y = P[a + ex]
    D = np.hypot(*(y - P[a]).T)
    for k in range(1, K):
        z = P[a + np.minimum(k, ex)]
        ok &= np.hypot(*(z - P[a]).T) + np.hypot(*(z - y).T) <= (1 + K2) * D + 1e-9
    v = y - P[a]
    ang[a[ok]] = np.arctan2(v[ok, 1], v[ok, 0])
    return ang


LS = (6, 12, 24)
BETAS = (1, 2, 4, 8)
S = int(sys.argv[1]) if len(sys.argv) > 1 else 30
acc = {l: {"mean": [], "loc": [], **{b: [] for b in BETAS}} for l in LS}
for rep in range(S):
    F = rpw()
    lines = [resample(q * H) for q in contourpy.contour_generator(z=F).lines(0.0)]
    lines = [q for q in lines if q is not None]
    for l in LS:
        mk = [(q, marks(q, l)) for q in lines]
        for th in (0.0, np.pi / 2):
            pts = []
            for q, an in mk:
                dd = np.abs((an - th + np.pi / 2) % np.pi - np.pi / 2)
                pts.append(q[dd <= SEC])
            pts = np.concatenate(pts) if pts else np.zeros((0, 2))
            G, _, _ = np.histogram2d(pts[:, 0], pts[:, 1], bins=(n // 4, n // 4), range=((0, SIZE), (0, SIZE)))   # cells of side 2
            G = G * 0.5 / 4.0                                                      # length density
            if th > 0: G = G.T                                                     # now the direction is the first axis
            loc = gaussian_filter1d(gaussian_filter1d(G, l / 2, axis=0), l / 2, axis=1)   # Gaussian weight of width l = local observable
            c = slice(int(1.5 * l), G.shape[0] - int(1.5 * l), max(1, l // 2))
            acc[l]["loc"].append(loc[c, c].ravel())
            acc[l]["mean"].append(G[c, c].mean())
            for b in BETAS:
                be, al = b * l, 4 * b * l
                if 2.2 * al > SIZE or al / 2 * 3 > G.shape[0] / 2: continue
                w = gaussian_filter1d(gaussian_filter1d(G, al / 2 / 2, axis=0, truncate=3), be / 2 / 2, axis=1, truncate=3)
                m0, m1 = int(1.5 * al / 2), int(1.5 * be / 2)
                acc[l][b].append(w[m0:-m0:max(1, al // 4), m1:-m1:max(1, be // 4)].ravel())
print("samples %d x 2 directions, box %d, u=0" % (S, SIZE))
for l in LS:
    X = np.concatenate(acc[l]["loc"]); mu = X.mean(); V0 = X.var()
    print("l=%2d: density of marked length %.5f (all nodal length 0.3536), Var X/(E X)^2 = %.2f" % (l, mu, V0 / mu ** 2))
    for b in BETAS:
        if not acc[l][b]: continue
        Y = np.concatenate(acc[l][b])
        V = ((Y - mu) ** 2).mean()
        print("     beta=%3d (= %d l), %6d windows: V = %.4f, V*beta/l = %.3f, Var(average)/(E X)^2 = %.4f" % (b * l, b, len(Y), V / V0, V / V0 * b, V / mu ** 2))
