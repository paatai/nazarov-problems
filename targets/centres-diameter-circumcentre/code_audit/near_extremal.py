# Curated by Paata Ivanisvili
"""(i) K_eps built from its definition as a polytope: diameter, circumscribed ball, centroid by the convex hull (no polar coordinates).  (ii) hill climbing for <g,v>/diam K started at these polytopes; the contact simplex and all other
vertices move, the contact points stay on the unit sphere, orthogonal to v, with 0 in their hull.  Theorem 1: never larger than h*_d.  Floating point."""
import sys, time, itertools, numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import brentq
hs = {3: .298540, 4: .344820}; rng = np.random.default_rng(1); sec = float(sys.argv[1])
def cen(V):
    h = ConvexHull(V); c = V.mean(0); X = V[h.simplices]-c; vol = np.abs(np.linalg.det(X)); return c+(vol[:, None]*X.sum(1)).sum(0)/vol.sum()/(V.shape[1]+1)
dia = lambda V: np.sqrt(((V[:, None]-V[None])**2).sum(2).max())
def hull01(P): n = P.shape[1]; A = np.vstack([P.T, np.ones(len(P))]); w = np.linalg.solve(A, np.r_[np.zeros(n), 1]) if len(P) == n+1 else None; return w is not None and w.min() >= 0
def T1(x, d, eta): s = np.sqrt(1-eta**2); return np.where(abs(x) <= s, np.sqrt(np.maximum(0, 1-x*x)), eta*(1-abs(x))/(1-s))
def T2(W, eta, c):
    D = np.sqrt(3.); s2 = (W*W).sum(1); beta = 1-2*(eta/D)**2; T = np.sqrt(np.maximum(0, (1-s2)/2)); o = np.where(s2 > beta)[0]; x = W[o]; lo = x.min(1); hi = x.max(1)
    for _ in range(45): k = (lo+hi)/2; z = np.minimum(x, k[:, None]); ok = (z*z).sum(1) <= beta*z.sum(1)**2; lo = np.where(ok, k, lo); hi = np.where(ok, hi, k)
    T[o] = np.minimum(T[o], eta/D*np.minimum(x, lo[:, None]).sum(1)); return D*np.minimum(T, W.min(1)/c)
def body(d, m, eps, n):
    N = d-m
    if m == 1: x = np.cos(np.linspace(0, np.pi, n+1)); eta = (d+1)/d*2*hs[d]; p = x[:, None]; T = T1(x, d, eta); P = np.array([[1.], [-1.]])
    else: W = np.array([w for w in itertools.product(range(n+1), repeat=3) if sum(w) == n])/n; a = 2*np.pi*np.arange(3)/3; P = np.c_[np.cos(a), np.sin(a)]; p = W @ P; T = T2(W, .742, .001) if d == 4 else np.sqrt(np.maximum(0, 1-(p*p).sum(1)))
    if N == 1: dirs = np.array([[1.]])
    elif N == 2: t = np.linspace(-eps, eps, 5); dirs = np.c_[np.cos(t), np.sin(t)]
    else: t = np.linspace(0, 2*np.pi, 7)[:-1]; dirs = np.vstack([[1, 0, 0], np.c_[np.full(6, np.cos(eps)), np.sin(eps)*np.cos(t), np.sin(eps)*np.sin(t)]])
    pos = T > 1e-9; V = np.vstack([np.c_[np.repeat(p[pos], len(dirs), 0), (T[pos][:, None, None]*dirs[None]).reshape(-1, N)]]); C = np.c_[P, np.zeros((m+1, N))]; return C, V
for d, m, n in ((3, 1, 40), (3, 2, 12), (4, 1, 24), (4, 2, 12)):
    for eps in (.4, .15): C, V = body(d, m, eps, n); K = np.vstack([C, V]); v = np.eye(d)[m]; g = cen(K); print("d=%d m=%d eps=%.2f: max|x| = %.6f, diam = %.6f (D_m = %.6f), <g,e>/diam = %.5f"%(d, m, eps, np.linalg.norm(K, axis=1).max(), dia(K), np.sqrt(2+2/m), g @ v/dia(K)))
    C, X = body(d, m, .15, max(8, n//2)); v = np.eye(d)[m]; f = lambda C, X: (lambda K: cen(K)[:] @ v/dia(K))(np.vstack([C, X])); val = v0 = f(C, X); st = .03; t0 = time.time(); it = 0
    while time.time()-t0 < sec:
        it += 1; Y = X.copy(); B = C.copy(); j = rng.integers(len(X), size=rng.integers(1, 6)); Y[j] += st*rng.normal(size=(len(j), d)); r = np.linalg.norm(Y, axis=1); Y /= np.maximum(1, r)[:, None]
        if m == 2 and rng.random() < .3:
            B[:, :m] += st*rng.normal(size=(m+1, m)); B /= np.linalg.norm(B, axis=1)[:, None]
            if not hull01(B[:, :m]): continue
        try: w = f(B, Y)
        except Exception: continue
        if w > val: X, C, val = Y, B, w; st = min(.05, st*1.05)
        else: st = max(.001, st*.99)
    print("   hill climbing, %d vertices, %d steps: %.5f -> %.5f ; h*_d = %.5f"%(len(X)+m+1, it, v0, val, hs[d]), flush=True)
