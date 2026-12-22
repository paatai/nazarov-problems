# Own tests of Theorem 3 (a), (b) and Theorem 2 in the plane (evidence only): stochastic ascent over polygons, fast vectorized centres.
import numpy as np, functools
from itertools import combinations
from scipy.spatial import ConvexHull
print = functools.partial(print, flush=True)
rng = np.random.default_rng(21)
C2 = {n: np.array(list(combinations(range(n), 2))) for n in range(3, 40)}; C3 = {n: np.array(list(combinations(range(n), 3))) for n in range(3, 40)}
a90 = np.linspace(0, np.pi, 121)[:-1]; U = np.c_[np.cos(a90), np.sin(a90)]
def circ(V):
    n = len(V); i, j = C2[n].T; c = (V[i]+V[j])/2; A, B, C = V[C3[n]].transpose(1, 0, 2); b = B-A; e = C-A; D = 2*(b[:, 0]*e[:, 1]-b[:, 1]*e[:, 0]); D = np.where(abs(D) < 1e-14, np.nan, D)
    bb = (b**2).sum(1); ee = (e**2).sum(1); x = np.c_[(e[:, 1]*bb-b[:, 1]*ee)/D, (b[:, 0]*ee-e[:, 0]*bb)/D]+A; c = np.r_[c, x[np.isfinite(x[:, 0])]]
    R = np.sqrt(((c[:, None]-V[None])**2).sum(-1).max(1)); k = R.argmin(); return c[k], R[k]
def inc(V):
    e = np.roll(V, -1, 0)-V; N = np.c_[e[:, 1], -e[:, 0]]/np.linalg.norm(e, axis=1)[:, None]; b = (N*V).sum(1); T = C3[len(V)]
    M = np.concatenate([N[T], np.ones((len(T), 3, 1))], -1); ok = abs(np.linalg.det(M)) > 1e-12; z = np.linalg.solve(M[ok], b[T][ok][..., None])[..., 0]
    f = ((z[:, :2]@N.T+z[:, 2:]) <= b+1e-10).all(1) & (z[:, 2] > 0); z = z[f]; k = z[:, 2].argmax(); return z[k, :2], z[k, 2]
def data(P):
    V = P[ConvexHull(P).vertices]; e = np.roll(V, -1, 0)-V; L = np.linalg.norm(e, axis=1); t = np.arctan2(e[:, 1], e[:, 0]); s = (((t-np.roll(t, 1)) % (2*np.pi))[:, None]*V).sum(0)/(2*np.pi); return V, s, L.sum()
def q(V, z):
    n = np.linalg.norm(z); X = V@U.T; r = (abs(U@z)/(X.max(0)-X.min(0))).max(); y = V@z; return max(r, n*n/(y.max()-y.min())) if n > 1e-13 else r
D = lambda V: np.sqrt(((V[:, None]-V[None])**2).sum(-1).max())
fun = {'<s-i,v>/(w/2)': lambda V, s, p: 2*q(V, s-inc(V)[0]), '|s-i|/(D/2)': lambda V, s, p: 2*np.linalg.norm(s-inc(V)[0])/D(V), '|s-i|/R': lambda V, s, p: np.linalg.norm(s-inc(V)[0])/circ(V)[1],
       '<s-o,v>/(w/2)': lambda V, s, p: 2*q(V, s-circ(V)[0]), '|s-o|/(D/(2 pi))': lambda V, s, p: 2*np.pi*np.linalg.norm(s-circ(V)[0])/D(V), '|s-o|/(R/pi)': lambda V, s, p: (lambda c: np.pi*np.linalg.norm(s-c[0])/c[1])(circ(V)),
       'max|s-x|/(pi wbar/4)': lambda V, s, p: 4*np.sqrt(((V-s)**2).sum(1).max())/p}     # wbar = per/pi
for nm, f in fun.items():
    best = 0
    for start in range(12):
        P = rng.normal(size=(rng.integers(4, 13), 2))*[1, rng.choice([.02, .3, 1])]; v = f(*data(P)); st = .3
        for t in range(6000):
            Q = P+st*rng.normal(size=P.shape)*rng.choice([.01, .1, 1])*[1, rng.choice([.03, 1])]*(rng.random((len(P), 1)) < rng.choice([.2, 1]))
            try: x = f(*data(Q))
            except Exception: continue
            if x > v: P, v = Q/np.abs(Q).max(), x
            else: st = max(st*.999, 1e-4)
        best = max(best, v)
    print('  sup found of %-22s: %.5f  (claimed: <= 1)' % (nm, best))
for n in (20, 38):
    a = np.linspace(0, np.pi, n); V, s, p = data(np.c_[np.cos(a), np.sin(a)]); print('  half-disc, %d-gon: |s-o| pi/R = %.5f, 2 pi|s-o|/D = %.5f' % (n, fun['|s-o|/(R/pi)'](V, s, p), fun['|s-o|/(D/(2 pi))'](V, s, p)))
# flat bodies: Theorem 3 (b), the case h_K(-v) = 0 (needs a separate argument in the text), and rectangles (non-unique incentre)
for w in (.5, .1, .01):
    a = np.linspace(0, np.arcsin(w), 9); V = np.r_[np.c_[np.cos(a), np.sin(a)], np.c_[-np.cos(a), np.sin(a)]]; V, s, p = data(V); print('  cap of height %.2f: <s-o,e2>/w = %.5f' % (w, s[1]/w))
# (5.2): V >= 2-D/2 on the whole parameter domain
d, y = np.meshgrid(np.linspace(0, np.pi/2, 1501), np.linspace(0, 1, 1501)); y = y*(np.pi/2-d); Vv = np.cos(d)*(np.cos(y)+y*np.sin(y))+np.pi/2*np.sin(d)*np.cos(y); print('  (5.2): min of V-2+max(sqrt 3, 2 cos delta)/2 = %.2e at delta = %.3f' % ((Vv-2+np.maximum(np.sqrt(3), 2*np.cos(d))/2).min(), d.flat[(Vv-2+np.maximum(np.sqrt(3), 2*np.cos(d))/2).argmin()]))
