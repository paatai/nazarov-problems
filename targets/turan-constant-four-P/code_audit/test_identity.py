# Curated by Paata Ivanisvili
# Hostile audit: the identity (2.4) at h=0. M(x) = int_{U(k)} tensor_s (U diag(x) U* - tau_s) dU on (C^k)^{tensor d}, computed exactly by Schur-Weyl duality:
# M(x) = sum_{K in [d]} prod_{s not in K}(-tau_s) sum_{lambda |- |K|, l(lambda)<=k} (s_lambda(x)/s_lambda(1^k)) P_lambda^K,  P_lambda^K = (f^lambda/|K|!) sum_{sigma in S_K} chi^lambda(sigma) sigma.
# Claim: for every space V with Wronskian prod(z-tau_s) the number c(x)=det f_i(x_j) prod j!/Delta(x) is an eigenvalue of M(x), with ONE eigenvector for all complex x.
import numpy as np, itertools, math
rng = np.random.default_rng(3)
CH = {0: {(): {(): 1}}, 1: {(1,): {(1,): 1}}, 2: {(2,): {(1, 1): 1, (2,): 1}, (1, 1): {(1, 1): 1, (2,): -1}},
      3: {(3,): {(1, 1, 1): 1, (2, 1): 1, (3,): 1}, (2, 1): {(1, 1, 1): 2, (2, 1): 0, (3,): -1}, (1, 1, 1): {(1, 1, 1): 1, (2, 1): -1, (3,): 1}},
      4: {(4,): {(1,)*4: 1, (2, 1, 1): 1, (2, 2): 1, (3, 1): 1, (4,): 1}, (3, 1): {(1,)*4: 3, (2, 1, 1): 1, (2, 2): -1, (3, 1): 0, (4,): -1}, (2, 2): {(1,)*4: 2, (2, 1, 1): 0, (2, 2): 2, (3, 1): -1, (4,): 0},
          (2, 1, 1): {(1,)*4: 3, (2, 1, 1): -1, (2, 2): -1, (3, 1): 0, (4,): 1}, (1,)*4: {(1,)*4: 1, (2, 1, 1): -1, (2, 2): 1, (3, 1): 1, (4,): -1}}}
def cyc(p):
    seen, c = set(), []
    for i in range(len(p)):
        if i not in seen:
            j, l = i, 0
            while j not in seen: seen.add(j); j = p[j]; l += 1
            c.append(l)
    return tuple(sorted(c, reverse=True))
def schur(lam, x):
    k = len(x); m = [(lam[k - 1 - l] if k - 1 - l < len(lam) else 0) + l for l in range(k)]
    return np.linalg.det(np.array([[t ** e for e in m] for t in x])) / np.linalg.det(np.array([[t ** e for e in range(k)] for t in x]))
def dimgl(lam, k):
    m = [(lam[k - 1 - l] if k - 1 - l < len(lam) else 0) + l for l in range(k)]; r = 1.
    for i in range(k):
        for j in range(i): r *= (m[i] - m[j]) / (i - j)
    return r
def perm_op(k, d, K, p):  # permutation of the tensor factors in K
    n = k ** d; A = np.zeros((n, n)); idx = list(itertools.product(range(k), repeat=d)); pos = {t: i for i, t in enumerate(idx)}
    for i, t in enumerate(idx):
        u = list(t)
        for a, b in enumerate(p): u[K[b]] = t[K[a]]
        A[pos[tuple(u)], i] = 1
    return A
def Mop(k, d, tau, x, cache):
    M = 0
    for r in range(d + 1):
        for K in itertools.combinations(range(d), r):
            w = np.prod([-tau[s] for s in range(d) if s not in K]) if r < d else 1.
            for lam, ch in CH[r].items():
                if len(lam) > k: continue
                if (K, lam) not in cache: cache[K, lam] = sum(ch[cyc(p)] * perm_op(k, d, K, p) for p in itertools.permutations(range(r))) * ch[(1,) * r] / math.factorial(r)
                M = M + w * schur(lam, x) / dimgl(lam, k) * cache[K, lam]
    return M
P = np.polynomial.polynomial
worst = 0; cnt = 0; wn = 0
for (k, degs) in [(2, (0, 3)), (2, (1, 2)), (2, (0, 4)), (2, (1, 3)), (2, (0, 5)), (2, (1, 4)), (2, (2, 3)), (3, (0, 1, 4)), (3, (0, 2, 3)), (3, (0, 1, 5)), (3, (0, 2, 4)), (3, (1, 2, 3))]:
    for _ in range(6):
        F = [np.concatenate([rng.normal(size=q) + 1j * rng.normal(size=q), [1.]]) for q in degs]; W = 0
        for p in itertools.permutations(range(k)):
            sg = (-1) ** sum(p[j] > p[i] for i in range(k) for j in range(i)); t = np.array([1. + 0j])
            for i in range(k): t = P.polymul(t, P.polyder(F[p[i]], i) if i else F[p[i]])
            W = P.polyadd(W, sg * t) if not np.isscalar(W) else sg * t
        W = P.polytrim(W, 1e-12); kap = W[-1]; tau = P.polyroots(W); d = len(tau); cache = {}; St = []
        for _ in range(4):
            x = rng.normal(size=k) + 1j * rng.normal(size=k); D = np.linalg.det(np.array([[P.polyval(t, f) for t in x] for f in F])) / kap
            for i in range(k):
                D *= math.factorial(i)
                for j in range(i): D /= (x[i] - x[j])
            M = Mop(k, d, tau, x, cache); St.append(M - D * np.eye(k ** d)); wn = max(wn, np.linalg.norm(M, 2) / np.prod([max(abs(x - t)) for t in tau])); 
        sv = np.linalg.svd(np.vstack(St), compute_uv=False); worst = max(worst, sv[-1] / sv[0]); cnt += 1
print("%d spaces (k=2,3; d=2,3,4; complex zeros, complex points): smallest singular value of the stacked M(x)-c(x) for 4 points x: %.1e (0 = common eigenvector)" % (cnt, worst))
print("largest ||M(x)|| / prod max|x_l-tau_s| = %.6f (<= 1 is used)" % wn)
