"""Curated by Paata Ivanisvili
Test of the two-sided estimate  c0 E(a) <= <G> <= C0 E(a)  (Lemmas 2 and 4 of the report) for bodies that are not smooth.
a = log rho_K, G = log(h_K/rho_K), E(a) = <|grad a|^2>, |grad a|(u) = tan(angle between u and the normal of K at rho_K(u)u).
For smooth bodies near the ball <G>/E(a) -> 1/2.  Evidence only (Monte Carlo on the sphere)."""
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(5)
def sph(N, n): x = rng.normal(size=(N, n)); return x/np.linalg.norm(x, axis=1)[:, None]
def polytope(V, n, M=60000):
    H = ConvexHull(V); nu, off = H.equations[:, :-1], -H.equations[:, -1]
    U = sph(M, n); G = np.empty(M); g2 = np.empty(M)
    for i in range(0, M, 4000):
        u = U[i:i+4000]; q = (u@nu.T)/off; j = q.argmax(1); N = q[np.arange(len(u)), j]
        c = np.sum(u*nu[j], 1); h = (u@V.T).max(1); G[i:i+4000] = np.log(h*N); g2[i:i+4000] = 1/c**2-1
    return G.mean(), g2.mean(), np.abs(np.log(off)).max()
for n in (3, 4, 5):
    for N in (30, 100, 400, 1500) if n < 5 else (100, 400):
        P = sph(N, n); V = np.r_[P, -P]
        g, e, size = polytope(V, n)
        H = ConvexHull(V); W = H.equations[:, :-1]/(-H.equations[:, -1])[:, None]      # vertices of the polar body
        g2, e2, _ = polytope(W, n)
        print(f"n={n}: conv of {2*N:5d} random points: sup|a| <= {size:.4f}  <G>/E(a) = {g/e:.4f};  polar body: {g2/e2:.4f}")
def revolution_max(a, n, M=20001):
    """a on [0, pi], symmetric; sup by a grid."""
    s = np.linspace(0, np.pi, M); r = a(s); G = np.empty(M); C = np.cos(s[1]-s[0])
    k = int(0.45*M/np.pi)
    ext = np.r_[r[k:0:-1], r, r[-2:-k-2:-1]]; off = np.arange(-k, k+1)*(s[1]-s[0]); lc = np.log(np.cos(off))
    for i in range(M): G[i] = (ext[i:i+2*k+1]+lc).max()-r[i]
    w = np.sin(s)**(n-2); da = np.gradient(r, s); return (w@G)/(w@da**2)
for n in (3, 5):
    for t in (0.3, 0.1, 0.03):
        cap = lambda s, t=t: np.where((d := np.minimum(s, np.pi-s)) < t, -np.log(np.cos(t-d)), 0.0)     # conv(B and two points)
        cut = lambda s, t=t: np.where((d := np.minimum(s, np.pi-s)) < t, np.log(np.cos(t)/np.cos(d)), 0.0)   # ball without two caps
        print(f"n={n} t={t}: ball with two cones: <G>/E(a) = {revolution_max(cap, n):.4f};  ball without two caps: {revolution_max(cut, n):.4f}")
