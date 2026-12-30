# Curated by Paata Ivanisvili
# T67, Section 6.1: numerical tests.  (a) (6.1): (d b - e_p - p)/n in K for random polytopes in R^3, all vertices p and random p in K;  (6.2);
# (b) the point pbar, z, q and Lemma 6.1 with the phi of the certificates (the proof of Lemma 6.1 uses n only as a parameter, so it is tested in the plane).
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(11)


def data3(P):
    H = ConvexHull(P); V = P[H.vertices]; T = P[H.simplices]; nu = H.equations[:, :3]; h = -H.equations[:, 3]; ar = .5 * np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); S = ar.sum()
    b = (ar[:, None] * T.mean(1)).sum(0) / S; a = (ar[:, None] * h[:, None] * nu).sum(0) / S; A = (ar[:, None, None] * nu[:, :, None] * nu[:, None, :]).sum(0) / S; Q = H.volume / S; return V, H.equations, b, a, A, Q


worst = 9; w2 = 9; U = rng.normal(size=(20000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
for _ in range(400):
    P = rng.normal(size=(rng.integers(4, 16), 3)) * np.exp(rng.normal(size=3)); V, eq, b, a, A, Q = data3(P); R = np.abs(V).max()
    for p in np.vstack([V, rng.dirichlet(np.ones(len(V)), 5) @ V]):
        q = (3 * b - (a - A @ p) - p) / 2; worst = min(worst, -(eq[:, :3] @ q + eq[:, 3]).max() / R)
        assert np.linalg.norm(a - A @ p) <= 3 * Q * (1 + 1e-9)
    w2 = min(w2, 1 - 3 * Q / (U @ V.T).max(1).mean())
print('(6.1): smallest distance of the point to the facet planes / size: %.2e (negative = outside)   (6.2): min of 1-dQ/(gamma_d M) = %.3f' % (worst, w2))


def load(fn):
    L = open(fn).read().split('\n')[1:]; d, NA, NB = map(int, L[0].split()); AL = np.array(L[1].split(), float) / 1024; BE = np.array(L[2].split(), float) / 1024; C = [np.array(l.split(), dtype=np.int64) for l in L[3:] if l]; return d, AL, BE, C


th = (np.arange(3600) + .5) / 3600 * 2 * np.pi; E = np.c_[np.cos(th), np.sin(th)]
for fn in ('cert10.txt', 'cert11.txt'):
    d, AL, BE, C = load(fn); n = d - 1; NA, NB = len(AL), len(BE); m = np.r_[-BE[:0:-1], AL]; mn = 9; cnt = 0
    def Jphi(f, tau):
        s = np.r_[f[0] / m[0], np.diff(f) / np.diff(m), f[-1] / m[-1]]; dl = np.diff(s); B = (s[0] + s[-1]) / 2; A = f[NB - 1] - .5 * (dl * abs(m)).sum(); return .5 * A + .5 * B * tau + .25 * np.sqrt(np.maximum(0, 1 - 2 * np.outer(tau, m) + m ** 2)) @ dl
    while cnt < 4000:
        k = rng.integers(3, 6); an = rng.uniform(0, 2 * np.pi, k); p = np.c_[np.cos(an), np.sin(an)]; l = rng.dirichlet(np.ones(k))
        # make sum l p = 0 : replace the last two points by solving a triangle if possible
        s = -(l[:-2, None] * p[:-2]).sum(0); r = np.linalg.norm(s); x, y = l[-2], l[-1]
        if not (abs(x - y) < r < x + y): continue
        c0 = (r * r + x * x - y * y) / (2 * r * x); e = s / r; f = np.array([-e[1], e[0]]); p[-2] = c0 * e + np.sqrt(1 - c0 * c0) * f; p[-1] = (s - x * p[-2]) / y
        c = C[rng.integers(len(C))]; T0, T1, Z0, Z1 = c[:4]; F = c[5:5 + NA] / 2 ** 30; EE = np.r_[F[0], c[5 + NA:] / 2 ** 30]; fv = np.r_[EE[:0:-1], F]
        v = np.array([np.cos(a := rng.uniform(0, 2 * np.pi)), np.sin(a)]); tau = p @ v; t = -tau.min(); j = tau.argmin(); z = (d - 2) * rng.uniform(Z0, Z1) / 1e7 * v; q = (z - p[j]) / n
        h = np.maximum((E @ p.T).max(1), E @ q); M = h.mean() * 2 * np.pi / 4; lo = (l * Jphi(fv, tau)).sum() + t / (2 * n); mn = min(mn, M - lo); cnt += 1
    print(fn, 'Lemma 6.1 in the plane, %d random cases: min of M - lower bound = %.4f' % (cnt, mn))
