# Curated by Paata Ivanisvili
"""Attempts to refute Theorem 5 (floating point, Monte Carlo).  Contact normals nu_1..nu_N with 0 in their convex hull and r > 0 are prescribed.  K = conv(B(0,r) u {x_1..x_n}) with <x_j,nu_k> <= r for
all j,k: then B(0,r) is a largest ball in K, so i = 0.  Circumradius: |x_j-o| <= 1, o = (1-r)e (so R <= 1);  diameter: |x_j| <= 1-r and distance to the axis Re at most 1/2 (so diam <= 1).
Gradient ascent for |s| over the points: d(s.e)/dx_j = E[1{y(G)=x_j}(G.e)G].  Final value with fresh samples.   Usage: t5_refute.py d seed seconds"""
import sys, time, numpy as np
d, seed, sec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(seed)
E = {8: (1.41100863, .77702744), 9: (1.44480409, .79365965), 5: (1.26987439, .69827094), 12: (1.523049, .829636)}[d]
unit = lambda v: v/np.linalg.norm(v, axis=-1, keepdims=True)
def normals(kind):
    if kind == "slab": v = unit(rng.normal(size=d)); return np.array([v, -v])
    if kind == "near slab": N = rng.integers(3, d+2); v = unit(rng.normal(size=d)); s = 10**rng.uniform(-2.5, -.3); A = unit(-v+s*rng.normal(size=(N-1, d))/np.sqrt(d))
    elif kind == "random": N = rng.integers(3, d+2); A = unit(rng.normal(size=(N-1, d)))
    else: k = rng.integers(2, 4); Q = np.linalg.qr(rng.normal(size=(d, d)))[0][:k]; A = unit(rng.normal(size=(rng.integers(k, k+2), k))) @ Q                                   # few dimensions
    w = rng.exponential(size=len(A)); return np.vstack([A, unit(-(w @ A))])
def feasible(X, nu, r, e, kind):                                                     # alternating projections, then shrinking towards 0 (an interior point)
    o = (1-r)*e
    for _ in range(25):
        for v in nu: X = X-np.maximum(X @ v-r, 0)[:, None]*v
        if kind == "R": Y = X-o; X = o+Y/np.maximum(1, np.linalg.norm(Y, axis=1))[:, None]
        else: X = X/np.maximum(1, np.linalg.norm(X, axis=1)/(1-r))[:, None]; P = X-(X @ e)[:, None]*e; f = np.maximum(1, 2*np.linalg.norm(P, axis=1)); X = (X @ e)[:, None]*e+P/f[:, None]
    t = 1/np.maximum(1, (X @ nu.T).max(1)/r); X = X*t[:, None]
    if kind == "R":                                                                   # |tX-o| <= 1 stays true for t <= 1 because 0 and X lie in the ball
        assert np.linalg.norm(X-o, axis=1).max() < 1+1e-9
    return X
def steiner(X, r, M):
    s = np.zeros(d); n = 0
    for _ in range(M):
        G = rng.normal(size=(50000, d)); G = np.vstack([G, -G]); S = G @ X.T; j = S.argmax(1); h = S[np.arange(len(G)), j]; q = np.linalg.norm(G, axis=1); y = np.where((h > r*q)[:, None], X[j], r*G/q[:, None]); s += y.sum(0); n += len(G)
    return s/n
best = {}; t0 = time.time(); runs = 0
while time.time()-t0 < sec:
    kn = ["slab", "near slab", "random", "few dimensions"][runs % 4]; kind = "RD"[(runs//4) % 2]; r = 10**rng.uniform(-2.3, -1); nu = normals(kn); runs += 1
    P = np.eye(d)-np.linalg.pinv(nu) @ nu if np.linalg.matrix_rank(nu, 1e-6) < d else np.eye(d); e = unit(P @ rng.normal(size=d)) if rng.random() < .8 else unit(rng.normal(size=d)); o = (1-r)*e*(kind == "R"); n = 260
    X = unit(e+rng.uniform(.2, 1.)*unit(rng.normal(size=(n, d)))); X = feasible(o+X if kind == "R" else X, nu, r, e, kind); step = .15
    for it in range(110):
        G = rng.normal(size=(16000, d)); G = np.vstack([G, -G]); S = G @ X.T; j = S.argmax(1); h = S[np.arange(len(G)), j]; q = np.linalg.norm(G, axis=1); on = h > r*q; g = np.zeros((n, d)); c = np.zeros(n); w = (G @ e)[:, None]*G
        np.add.at(g, j[on], w[on]); np.add.at(c, j[on], 1); X = X+step*g/np.maximum(c, 1)[:, None]/np.sqrt(d); step *= .985
        if it % 10 == 9: y = np.where(on[:, None], X[j], r*G/q[:, None]); s = y.mean(0); e = unit(s)
        X = feasible(X, nu, r, e, kind)
    s = steiner(X, r, 6); D = np.linalg.norm(s); key = (kn, kind); L = E[0] if kind == "R" else E[1]
    if D-L > best.get(key, (-9,))[0]: best[key] = (D-L, r, len(nu), D)
print("d=%d seed %d: %d bodies; E_(d-1) = %.5f, E'_(d-1) = %.5f"%(d, seed, runs, *E))
for k, v in sorted(best.items()): print("  %-15s %s: largest quotient %.4f, minus the bound: %+.4f   (r = %.4f, %d normals)"%(k[0], "R   " if k[1] == "R" else "diam", v[3], v[0], v[1], v[2]))
