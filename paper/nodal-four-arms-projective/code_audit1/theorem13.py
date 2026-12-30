# Curated by Paata Ivanisvili
# Theorem 1.3 for small even n: Palm probability that no two of the four sectors at a zero saddle x are joined in the whole sphere, against 2/((n-1)(n+2)).
# Lemma 4.1: n^2 sup |Q_k - J_k| for a few k, with the radius n+1/2.
import numpy as np
from math import lgamma
from scipy.special import lpmv, jv
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull
rng = np.random.default_rng(4)
def Q(n, k, th):
    v = np.exp(.5*(lgamma(n-k+1)-lgamma(n+k+1)))*lpmv(k, n, np.cos(th)); s = np.exp(.5*(lgamma(n-k+1)-lgamma(n+k+1)))*lpmv(k, n, np.cos(1e-2/n**.5)); return v*np.sign(s)
for n in (40, 80, 160, 320):
    r = np.linspace(.01, 12, 400); print("n %4d  n^2 max|Q_k-J_k|, k=0,2,3,5,8:" % n, " ".join("%.2f" % (n*n*np.abs(Q(n, k, r/(n+.5))-jv(k, r)).max()) for k in (0, 2, 3, 5, 8)))
def run(n, S, V):
    m = int(V/2); i = np.arange(m)+.5; z = 1-i/m; ph = np.pi*(1+5**.5)*i; X = np.c_[np.cos(ph)*np.sqrt(1-z*z), np.sin(ph)*np.sqrt(1-z*z), z]; X = np.r_[X, -X]
    cap = .35/n; th = np.arccos(np.clip(X[:, 2], -1, 1)); X = X[(th > cap) & (th < np.pi-cap)]
    ring = 48; a = 2*np.pi*np.arange(ring)/ring; R1 = np.c_[np.sin(cap)*np.cos(a), np.sin(cap)*np.sin(a), 0*a+np.cos(cap)]; X = np.r_[R1, -R1, X]        # first 48 points: circle about x
    T = ConvexHull(X).simplices; th = np.arccos(np.clip(X[:, 2], -1, 1)); om = np.arctan2(X[:, 1], X[:, 0])
    inner = (th < cap*1.0001) | (th > np.pi-cap*1.0001)
    E = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [0, 2]]]), 1), axis=0); d = np.abs(np.arange(ring)[:, None]-np.arange(ring)); 
    both = inner[E[:, 0]] & inner[E[:, 1]]; gap = np.abs(((om[E[:, 0]]-om[E[:, 1]]+np.pi) % (2*np.pi))-np.pi); E = E[~(both & (gap > 2*np.pi/ring*1.01))]                # no edges across the two caps
    B = np.concatenate([np.array([Q(n, k, th)*np.cos(k*om), Q(n, k, th)*np.sin(k*om)]) for k in range(2, n+1)])*2**.5; num = den = 0; w2 = 0; hit = []
    for _ in range(S):
        c = rng.normal(size=len(B)); w = (c[0]**2+c[1]**2)/2; f = c @ B; s = f > 0; e = E[s[E[:, 0]] == s[E[:, 1]]]; lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(X),)*2), directed=False)[1]
        a0 = np.arctan2(c[1], c[0])/2; p = [int(round((a0+j*np.pi/2)/(2*np.pi)*ring)) % ring for j in range(4)]           # centres of the sectors +,-,+,-
        ok = lab[p[0]] != lab[p[2]] and lab[p[1]] != lab[p[3]]; hit.append(w*ok); den += w
    hit = np.array(hit); return hit.sum()/den, hit.std()/S**.5
for n, S, V in ((4, 6000, 6000), (6, 6000, 9000), (8, 5000, 14000), (10, 4000, 20000)):
    p, e = run(n, S, V); print("n %2d: probability %.4f +- %.4f, bound 2/((n-1)(n+2)) = %.4f" % (n, p, e, 2/((n-1)*(n+2))), flush=True)
