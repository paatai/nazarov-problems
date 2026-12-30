# Curated by Paata Ivanisvili
# Test of one block (Lemma 2.2) for p != 2. Evidence only.
# (A) one Riesz transform in the plane, Omega = theta_1, zero of order 1, points of the proof of Theorem 1.4;
# (B) flat zero Omega(t) = exp(-1/t), points of the proof of Theorem 1.3 (z_0, lambda found by search).
# Normal form: v_i = u_i^(1-p') f(y_i), kap = k/(h u).  T: K^(1/p-1) |kap v|_p / |v|_p ;  T*: K^(-1/p') |kap^t v|_p' / |v|_p'.
# Computed: the norm (power method for positive matrices), the largest ratio for ONE function q 1_I, q of degree <= D,
# all intervals I (or a sample), and for families of functions (vector-valued ratio), by gradient ascent from many starts.
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5)

def opnorm(M, p):                      # sup |M v|_p/|v|_p for a positive matrix
    v = np.ones(M.shape[1]); q = p/(p-1)
    for _ in range(400):
        w = M @ v; z = M.T @ (w**(p-1)); v = z**(q-1); v /= np.linalg.norm(v, p)
    return np.linalg.norm(M @ v, p)

def basis(cols):                       # orthonormal basis of the span, columns scaled to maximum 1
    B = np.array([np.exp(c-c.max()) if c.ndim == 1 else c for c in cols]).T
    Q, R = np.linalg.qr(B); return Q

def ratio(M, V, p, L, starts):         # sup over L functions v_l = V c_l of |(sum |M v_l|^2)^(1/2)|_p/|(sum |v_l|^2)^(1/2)|_p
    A = M @ V; r = V.shape[1]; best = 0.
    def fun(c):
        C = c.reshape(r, L); X = A @ C; Y = V @ C
        a = np.sqrt((X**2).sum(1)+1e-300); b = np.sqrt((Y**2).sum(1)+1e-300)
        Sa, Sb = (a**p).sum(), (b**p).sum()
        g = A.T @ (X*a[:, None]**(p-2))/Sa-V.T @ (Y*b[:, None]**(p-2))/Sb
        return -(np.log(Sa)-np.log(Sb))/p, -g.ravel()
    for _ in range(starts):
        o = minimize(fun, rng.normal(size=r*L), jac=True, method='L-BFGS-B', options={'maxiter': 200})
        best = max(best, np.exp(-o.fun))
    return best

def family(M, blocks, p, starts):      # quadratic test: several (I, q) at once; blocks = list of V (zero outside I)
    best = 0.; As = [M @ V for V in blocks]; sz = [V.shape[1] for V in blocks]; cut = np.cumsum([0]+sz)
    def fun(c):
        X = np.array([A @ c[i:j] for A, i, j in zip(As, cut, cut[1:])]).T; Y = np.array([V @ c[i:j] for V, i, j in zip(blocks, cut, cut[1:])]).T
        a = np.sqrt((X**2).sum(1)+1e-30); b = np.sqrt((Y**2).sum(1)+1e-30); Sa, Sb = (a**p).sum(), (b**p).sum()
        g = np.concatenate([A.T @ (X[:, l]*a**(p-2))/Sa-V.T @ (Y[:, l]*b**(p-2))/Sb for l, (A, V) in enumerate(zip(As, blocks))])
        return -(np.log(Sa)-np.log(Sb))/p, -g
    for _ in range(starts):
        o = minimize(fun, rng.normal(size=cut[-1]), jac=True, method='L-BFGS-B', options={'maxiter': 300}); best = max(best, np.exp(-o.fun))
    return best

def intervals(K, cap):
    al = [(a, b) for a in range(K) for b in range(a+1, K+1)]
    if len(al) <= cap: return al
    ii = rng.choice(len(al), cap, replace=False); return [al[i] for i in ii]+[(0, K), (0, 1), (K-1, K), (0, K//2), (K//2, K)]

def analyse(name, kap, p, lamT, lamS, kind):
    # kap[j, i]; lamT, lamS: exponents (natural logarithm) of the sequences for T and T*, as functions of D; kind 'exp' or 'poly'
    K2, K1 = kap.shape; q = p/(p-1); K = min(K1, K2)
    s, r = (1/K, 1.) if p >= 2 else (1., 1/K)
    # T : f -> v = u^(1-p') f ; norm of f: (s sum |v|^p)^(1/p); Tf/h = s kap v ; weight r
    MT = kap*s*(r/s)**(1/p); MS = kap.T*r*(s/r)**(1/q)
    line = f"{name}: K1={K1:4d} K2={K2:4d} norm {opnorm(MT, p):7.2f} |"
    for D in (0, 1, 3):
        res = []
        for M, lam, pp, k in ((MT, lamT, p, K1), (MS, lamS, q, K2)):
            idx = np.arange(1, k+1, dtype=float); best = 0.; Vs = []
            for a, b in intervals(k, 25):
                L = [l*idx[a:b] for l in lam(D)] if kind == 'exp' else None
                if kind == 'exp': V = basis(L)
                else:
                    t = idx[a:b]; lead = lam(0)[0]*t; lead = np.exp(lead-lead.max()); c0 = t[-1] if lam(0)[0] > 0 else t[0]
                    B = np.array([lead*((t-c0)/3)**d for d in range(min(D+1, b-a))]).T; B /= np.abs(B).max(0); V = np.linalg.qr(B)[0]
                if V.shape[1] > V.shape[0]: V = V[:, :V.shape[0]]
                best = max(best, ratio(M[:, a:b], V, pp, 1, 3)); W = np.zeros((k, V.shape[1])); W[a:b] = V; Vs.append(W)
            fam = 0.
            for _ in range(4): fam = max(fam, family(M, [Vs[i] for i in rng.choice(len(Vs), min(8, len(Vs)), replace=False)], pp, 2))
            res.append((best, fam))
        line += f" D={D}: T {res[0][0]:.2f}/{res[0][1]:.2f}, T* {res[1][0]:.2f}/{res[1][1]:.2f} |"
    print(line, flush=True)

print("columns: norm of T; then for each D the largest test ratio for one function / for families, for T and T*")
for p in (3., 1.4):
    for K in (4, 16, 64, 256):
        q = p/(p-1); m, n = 1, 2
        # Theorem 1.4 needs m/(p-1) not integer: p=3 -> 1/2; p=1.4 -> 2.5
        K1, K2 = (K, int(np.ceil(K**(p/2)))) if p >= 2 else (int(np.ceil(K**(q/2))), K)
        i, j = np.arange(1, K1+1), np.arange(1, K2+1)
        kap = (1+4.**(-(j[:, None]+i[None, :])))**(-(n+1)/2)
        analyse(f"(A) p={p} K={K:3d}", kap, p, lambda D: [np.log(2)*(m*(q-1)-l) for l in range(D+1)], lambda D: [np.log(2)*((n+m)*(p-1)+l) for l in range(D+1)], 'exp')
def affine(f, kappa):                  # Lemma 4.1 by search
    z = .05
    while True:
        h = z*1e-6; lam = (f(z+h)-f(z))/h; zz = np.linspace(0, kappa/lam, 400)
        if z+kappa/lam < .5 and np.all(f(z+zz) >= f(z)+lam*zz-1): return z, lam
        z *= .8
for p in (3., 1.4):
    for K in (4, 16):
        q = p/(p-1); K1, K2 = (K, int(np.ceil(K**(p/2)))) if p >= 2 else (int(np.ceil(K**(q/2))), K)
        f = lambda t: -1/np.arctan(t); z0, lam = affine(f, K1+K2)
        i, j = np.arange(1, K1+1), np.arange(1, K2+1); z = z0+(i[None, :]+j[:, None])/lam
        kap = np.exp(f(z)-f(z0)-(i[None, :]+j[:, None]))*(1+z*z)**-1.
        assert kap.min() > np.exp(-1)*.6 and kap.max() <= 1.0001
        analyse(f"(B) p={p} K={K:3d} z0={z0:.1e}", kap, p, lambda D: [-(q-1)], lambda D: [-(p-1)], 'poly')
