# Curated by Paata Ivanisvili
"""Own tests with polytopes (floating point, no proof), d = 2, 3, 4.  (A) Theorem 1: hill climbing for <g,v>/diam K, v orthogonal to contact points with 0 in their hull.  (B) (2.3) for every face G of the contact simplex,
in the sharper form int_{K n A_G}(<x,v>-D h_{m,d})dx <= 0, m = dim G.  (C) the bodies K_eps of Theorem 2: diameter, circumscribed ball, centroid."""
import sys, time, itertools, numpy as np
from scipy.spatial import ConvexHull, Delaunay
rng = np.random.default_rng(int(sys.argv[1])); sec = float(sys.argv[2]); hs = {2: .213937, 3: .298540, 4: .344820}; H = {(1, 2): .21394, (1, 3): .29855, (2, 3): .2887, (1, 4): .34483, (2, 4): .3450, (3, 4): .3062}                # h*_d ; values/upper bounds of h_{m,d}
unit = lambda x: x/np.linalg.norm(x)
def simplex(n, d):                                                                              # n+1 unit vectors in R^n x 0 with 0 in the interior of their hull
    while True:
        A = rng.normal(size=(n, n)); A /= np.linalg.norm(A, axis=1)[:, None]; w = rng.exponential(size=n); q = -(w @ A); P = np.vstack([A, unit(q)])
        if np.linalg.norm(q) > .05*w.sum() and abs(np.linalg.det(np.c_[P, np.ones(n+1)])) > .02: return np.c_[P, np.zeros((n+1, d-n))]
def cen(V):
    h = ConvexHull(V); c = V.mean(0); X = V[h.simplices]-c; vol = np.abs(np.linalg.det(X)); return c+(vol[:, None]*X.sum(1)).sum(0)/vol.sum()/(V.shape[1]+1), h
dia = lambda V: np.sqrt(((V[:, None]-V[None])**2).sum(2).max())
best = {}; t0 = time.time(); face = {}; nb = 0
while time.time()-t0 < sec:
    d = rng.choice([2, 3, 3, 4, 4]); n = rng.integers(1, d); P = simplex(n, d); 
    if rng.random() < .5: G = np.eye(n+1)-1/(n+1); u, s, vh = np.linalg.svd(G); Q = u[:, :n]*s[:n]; P = np.c_[Q/np.linalg.norm(Q, axis=1)[:, None], np.zeros((n+1, d-n))]                       # regular contact simplex
    v = np.zeros(d); v[n:] = unit(rng.normal(size=d-n)); k = [10, 16, 26][d-2]; X = rng.normal(size=(k, d)); X /= np.linalg.norm(X, axis=1)[:, None]; X *= rng.random((k, 1))**.3; X = X-np.minimum(X @ v, 0)[:, None]*v*rng.choice([0, 2])
    f = lambda X: (lambda V: cen(V)[0] @ v/dia(V))(np.vstack([P, X]))
    try: val = f(X)
    except Exception: continue
    st = .3
    for it in range(700 if d < 4 else 450):
        Y = X.copy(); j = rng.integers(k, size=rng.integers(1, 4)); Y[j] += st*rng.normal(size=(len(j), d)); r = np.linalg.norm(Y, axis=1); Y /= np.maximum(1, r)[:, None]
        try: w = f(Y)
        except Exception: continue
        if w > val: X, val = Y, w; st = min(.4, st*1.1)
        else: st = max(.004, st*.985)
    key = (int(d), int(n)); best[key] = max(best.get(key, -9), val); nb += 1
    V = np.vstack([P, X]); D = dia(V); T = Delaunay(V); S = V[T.simplices]; vol = np.abs(np.linalg.det(S[:, 1:]-S[:, :1])); pr = vol/vol.sum(); i = rng.choice(len(pr), 60000, p=pr); w = rng.exponential(size=(60000, d+1)); w /= w.sum(1)[:, None]; Z = np.einsum("ij,ijk->ik", w, S[i])     # uniform points of K
    xi = Z[:, :n]; B = P[:, :n]; dist = np.full(len(Z), 9.); lab = np.zeros(len(Z), int); fs = [c for m in range(1, n+2) for c in itertools.combinations(range(n+1), m)]
    for a, c in enumerate(fs):                                                                  # nearest point of the contact simplex: minimum over all faces of the distance to the affine hull with nonnegative coordinates
        C = B[list(c)]; M = (C[1:]-C[0]).T; y = xi-C[0]; t = np.linalg.lstsq(M, y.T, rcond=None)[0].T if len(c) > 1 else np.zeros((len(Z), 0)); ok = (t >= -1e-12).all(1) & (t.sum(1) <= 1+1e-12); e = np.linalg.norm(y-(t @ M.T if len(c) > 1 else 0), axis=1); up = ok & (e < dist-1e-12); dist[up] = e[up]; lab[up] = a
    for a, c in enumerate(fs):
        m = len(c)-1; on = lab == a
        if m == 0: face[("m=0 mass", int(d))] = max(face.get(("m=0 mass", int(d)), 0), on.mean()); continue
        if on.sum() > 300: x = Z[on] @ v-D*H[(m, int(d))]; face[(int(d), m)] = max(face.get((int(d), m), -9), x.mean()+0*x.std())
print(nb, "bodies"); print("(A) largest <g,v>/diam:", {str(k): round(float(x), 4) for k, x in sorted(best.items())}, " h*_d:", hs); print("(B) largest mean of <x,v>-D h_{m,d} over K n A_G (must be <= 0):", {str(k): round(float(x), 4) for k, x in sorted(face.items(), key=str)})
for d, m in ((3, 1), (3, 2), (4, 1), (4, 2), (4, 3)):                                           # (C)
    N = d-m; Gm = np.eye(m+1)-1/(m+1); u, s, vh = np.linalg.svd(Gm); Q = u[:, :m]*s[:m]; Q /= np.linalg.norm(Q, axis=1)[:, None]; Dm = np.sqrt(2+2/m); c = rng.uniform(.3, 1.2, m+1); w = rng.exponential(size=(4000, m+1)); w /= w.sum(1)[:, None]; w = np.vstack([np.eye(m+1), w]); q = np.sqrt(np.maximum(0, (1-(w**2).sum(1))/2)); T = np.minimum(q, (w/c).min(1)); eps = np.pi/4
    y = rng.normal(size=(len(w), N)); y /= np.linalg.norm(y, axis=1)[:, None]; e1 = np.eye(N)[0]
    if N > 1: z = y-(y @ e1)[:, None]*e1; z /= np.linalg.norm(z, axis=1)[:, None]; a = eps*rng.random(len(w))**.3; y = np.cos(a)[:, None]*e1+np.sin(a)[:, None]*z
    else: y = np.ones((len(w), 1))
    V = np.c_[w @ Q, (Dm*T)[:, None]*y]; print("(C) d=%d m=%d: max|x| = %.6f, diam = %.6f, D_m = %.6f"%(d, m, np.linalg.norm(V, axis=1).max(), dia(V[:2500]), Dm))
