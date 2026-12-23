# Curated by Paata Ivanisvili
# Audit of Lemma 4.3 (averaging).  The proof uses only (4.3); so with
#   s := max_t avg_x [ n_t(x)^{1/m} lambda_t(x) 1{n_t>=2, lambda_t>=1} ] / K^{1/m}
# it proves avg ell <= 23 s whenever lambda_0 >= 1 (constant 16 C_m absorbed in s).  We attack this inequality:
# (A) level-homogeneous trees (all points alike), optimised over the profile eta_t, for m = 1, 2, 3;
# (B) random inhomogeneous multiscale trees with exact ball counts from an ultrametric model;
# (C) genuine Euclidean point sets in the plane (counts by brute force).
# For m = 1 the ratio must be unbounded (the lemma is false there), for m >= 2 bounded.
import numpy as np, math, sys
rng = np.random.default_rng(7)

def ratio_profile(eta, lam0, m, K):
    # eta[t], t=0..; homogeneous set: n_t = 1 + eta_t (K-1); eta_t < 1/(K-1) counts as 0
    t = np.arange(len(eta)); n = 1 + eta*(K-1)
    lam = lam0 + t*math.log(2) + np.log(n/K)/m
    ok = (n >= 2) & (lam >= 1)
    s = np.max(np.where(ok, (n/K)**(1/m)*lam, 0))
    avgell = math.log(2)*(2 + eta[1:].sum())
    return avgell/s, s

print("(A) homogeneous profiles eta_t = min(1,(s/(lam0+t log2))^m): ratio avg ell / s, K = 1e40 (only the limit structure matters)")
for m in (1, 2, 3):
    row = []
    for s in (1.0, 3.0, 10.0, 30.0, 100.0, 1000.0):
        lam0 = 1.0; K = 1e40; t = np.arange(0, 40000)
        # solve eta^{1/m} (lam0 + t log2 + log(eta)/m) = s for eta (fixed point)
        eta = np.ones(len(t))
        for _ in range(60):
            eta = np.minimum(1, (s/np.maximum(1.0, lam0+t*math.log(2)+np.log(eta)/m))**m)
        eta = np.where(eta*(K-1) >= 1, eta, 0)
        r, s1 = ratio_profile(eta, lam0, m, K); row.append("%.2f" % r)
    print("   m=%d:" % m, row)

def tree_counts(K, depth, m, mode):
    # ultrametric model: point = leaf path; |x-y| in (rho_{t+1}, rho_t] iff paths agree up to level t (t>=0), split at level t+1
    lab = np.zeros(K, dtype=np.int64); levels = [lab.copy()]
    for t in range(1, depth):
        new = lab.copy(); nxt = 0; out = np.zeros(K, dtype=np.int64)
        for c in np.unique(lab):
            idx = np.where(lab == c)[0]; b = 2**m
            if mode == 'dirichlet': w = rng.dirichlet(np.full(b, rng.choice([0.02, 0.1, 0.5, 5])))
            elif mode == 'one-heavy': h = rng.random()**0.2; w = np.r_[h, np.full(b-1, (1-h)/(b-1))]
            elif mode == 'stay': w = np.r_[1.0, np.zeros(b-1)] if rng.random() < 0.9 else np.full(b, 1/b)
            ch = rng.choice(b, size=len(idx), p=w/w.sum()); out[idx] = nxt+ch; nxt += b
        lab = out; levels.append(lab.copy())
    return levels
def ratio_tree(levels, lam0, m):
    K = len(levels[0]); s = 0; g = []
    for t, lab in enumerate(levels):
        _, inv, cnt = np.unique(lab, return_inverse=True, return_counts=True); n = cnt[inv]
        g.append(((n-1)/(K-1)).mean()); lam = lam0+t*math.log(2)+np.log(n/K)/m
        s = max(s, np.mean(np.where((n >= 2) & (lam >= 1), n**(1/m)*lam, 0))/K**(1/m))
    return math.log(2)*(2+sum(g[1:]))/s
print("(B) random inhomogeneous trees: largest ratio avg ell / s seen (bound from the proof: 23)")
for m in (2, 3):
    for mode in ('dirichlet', 'one-heavy', 'stay'):
        best = 0
        for trial in range(40):
            K = int(rng.choice([200, 1000, 3000])); depth = int(rng.choice([8, 20, 60]))
            best = max(best, ratio_tree(tree_counts(K, depth, m, mode), 1.0, m))
        print("   m=%d %-10s max ratio %.2f" % (m, mode, best))

def euclid_ratio(Y, m, lam0=1.0):
    K = len(Y); d = np.linalg.norm(Y[:, None]-Y[None], axis=2); r = 1.0
    off = ~np.eye(K, dtype=bool); avl = np.log(4*r/d[off]).mean(); s = 0
    for t in range(0, 70):
        rho = 2*r*2.0**(-t); n = (d <= rho).sum(1); lam = lam0+np.log((n/K)**(1/m)*2**t)
        s = max(s, np.mean(np.where((n >= 2) & (lam >= 1), n**(1/m)*lam, 0))/K**(1/m))
        if n.max() < 2: break
    return avl/s
print("(C) planar sets, K = 1200: ratio avg ell / s")
K = 1200
def clusters(sizes, scales):
    out = []
    for n, sc in zip(sizes, scales): out.append(rng.uniform(-0.6, 0.6, 2)+sc*rng.normal(size=(n, 2)))
    return np.vstack(out)
tests = {'uniform': rng.uniform(-.7, .7, (K, 2)),
  'dyadic clusters, scale 2^-j^2': clusters([600, 300, 150, 75, 38, 37], [2.0**(-j*j) for j in range(1, 7)]),
  'dyadic clusters, scale 2^-40/j': clusters([600, 300, 150, 75, 38, 37], [2.0**(-40/j) for j in range(1, 7)]),
  'nested: fraction (1/t)^2 inside 2^-t': np.vstack([[2.0**(-1/math.sqrt(max(u, 1e-3)))*np.array([math.cos(a), math.sin(a)])] for u, a in zip(rng.random(K), 2*math.pi*rng.random(K))]),
  '35 clusters of 34, scale 1e-9': clusters([34]*35+[10], [1e-9]*36), '600 pairs at 1e-12': np.repeat(rng.uniform(-.7, .7, (600, 2)), 2, axis=0)+1e-12*rng.normal(size=(K, 2))}
for k, Y in tests.items():
    Y = Y/max(1, np.linalg.norm(Y, axis=1).max()*1.0001); print("   %-40s %.2f" % (k, euclid_ratio(Y, 2)))

# (D) the worst case suggested by the proof: ONE nested cluster, fraction eta_t = (s/(lam0+t log2))^{m/(m+1)} of the points within 2^-t of a centre.
#     Then avg ell / s -> 1 + 1/(p-1) = 2m/(m-1), p = 2m/(m+1): 4 for m=2, 3 for m=3, unbounded (logarithmically) for m=1.
print("(D) one nested cluster at all scales, K = infinity: ratio avg ell / s for s = 3, 30, 300, 3000")
for m in (1, 2, 3):
    row = []
    for s in (3., 30., 300., 3000.):
        t = np.arange(0, 4000000); lam = 1+t*math.log(2); eta = np.minimum(1, (s/lam)**(m/(m+1)))
        s1 = np.max(eta**(1+1/m)*(lam+np.log(eta)/m)); row.append("%.2f" % (math.log(2)*(2+(eta[1:]**2).sum())/s1))
    print("   m=%d:" % m, row)
print("(D') the same in the plane, K = 2500 points (scales down to 1e-300)")
for s in (2., 5., 10.):
    K = 2500; u = rng.random(K); lam = s*u**(-1.5); tt = np.minimum((lam-1)/math.log(2), 990.); ang = 2*math.pi*rng.random(K)
    Y = 2.0**(-np.maximum(tt, 0))[:, None]*np.c_[np.cos(ang), np.sin(ang)]*0.99
    d = np.linalg.norm(Y[:, None]-Y[None], axis=2); off = ~np.eye(K, dtype=bool); avl = np.log(4/np.maximum(d[off], 1e-300)).mean(); S = 0
    for t in range(0, 995):
        n = (d <= 2*2.0**(-t)).sum(1); la = 1+np.log((n/K)**.5)+t*math.log(2); S = max(S, np.mean(np.where((n >= 2) & (la >= 1), n**.5*la, 0))/K**.5)
        if n.max() < 2: break
    print("   s=%4.1f: ratio %.2f" % (s, avl/S))
