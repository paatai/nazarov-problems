# Curated by Paata Ivanisvili
# Hostile audit A2 of leja-complex-3 (N162): tau-Leja sequences on sets with corners (own program, evidence only).
# K is replaced by a fine grid (clustered at the end points and at the corners).  For tau < 1 an adversary chooses the next node
# among all admissible points |w_j(x)| >= tau max|w_j|: 'near' = closest to the corner, 'cluster' = closest to an old node,
# 'random', 'end' = closest to the left end.  Printed: Lambda_n, a_n = max_k ||L_{k,n}||_K, and, for the maximizing pair (k,x),
# |L_{k,n}(x)| <= I_tau(x_k,...,x_{n-1},x) (Lemma 0) with exact I_tau, and log I_tau/log(D/Delta) for these points (Theorem A).
import numpy as np, sys
rng = np.random.default_rng(3)
TH = np.arctan(1/6)
def log_I(x, lt):
    q = len(x)-1
    with np.errstate(divide='ignore'): A = np.log(np.abs(x[:, None]-x[None, :]))
    cost = np.full(q+1, np.inf); cost[q] = lt
    for j in range(q-1, 0, -1):
        c = cost[j+1:]+A[j+1:, j]; cost[j+1:] = c; cost[j] = c.min()+lt
    return (cost[1:]+A[1:, 0]).min()-A[0, 1:].sum()
cheb = lambda m: (1-np.cos(np.pi*np.arange(m+1)/m))/2                      # [0,1], clustered at both ends
def cantor(m):
    C = np.array([0., 1.])
    for _ in range(m): C = np.concatenate([C/3, (C+2)/3])
    return np.unique(np.round(C, 14))
u = np.exp(1j*(np.pi-TH))
def sets():
    s = cheb(2500); yield 'bent segment', np.concatenate([u*s[::-1], s[1:]]), 0j
    yield 'bent, lengths 5 and 1', np.concatenate([5*u*s[::-1], s[1:]]), 0j
    C = cantor(10); yield 'two Cantor sets', np.concatenate([u*C[::-1], C[1:]]), 0j
    yield 'segments [0,1], 2+t e^{i th}', np.concatenate([s, 2+s*np.exp(1j*TH)]), 1+0j
    k = 24; r = np.random.default_rng(5); L = r.dirichlet(np.ones(k)); ang = np.sort(r.uniform(0, TH, k)); V = np.concatenate([[0], np.cumsum(L*np.exp(1j*ang))]); c = cheb(200)
    yield 'polygonal arc, 23 corners', np.unique(np.concatenate([V[i]+(V[i+1]-V[i])*c for i in range(k)])), V[12]
def sequence(K, corner, tau, rule, start, n):
    i = {'corner': np.argmin(np.abs(K-corner)), 'end': 0, 'random': rng.integers(len(K))}[start]
    idx = [i]; lw = np.full(len(K), 0.0); near = np.full(len(K), np.inf)
    for j in range(1, n+1):
        with np.errstate(divide='ignore'): lw = lw+np.log(np.abs(K-K[idx[-1]]))
        near = np.minimum(near, np.abs(K-K[idx[-1]]))
        if j == n: break
        ok = np.flatnonzero(lw >= lw.max()+np.log(tau)-1e-12) if tau < 1 else np.array([np.argmax(lw)])
        key = {'near': np.abs(K[ok]-corner), 'cluster': near[ok], 'end': np.abs(K[ok]-K[0]), 'random': rng.random(len(ok))}[rule]
        idx.append(int(ok[np.argmin(key)]))
    return np.array(idx)
def analyse(K, idx, n, tau):
    X = K[idx[:n]]
    with np.errstate(divide='ignore'): A = np.log(np.abs(K[:, None]-X[None, :]))
    A[idx[:n], np.arange(n)] = 0.0; lw = A.sum(1); ld = lw[idx[:n]].copy()          # log|w_n'(x_k)|
    L = lw[:, None]-A-ld[None, :]
    mask = np.zeros(len(K), bool); mask[idx[:n]] = True; L[mask] = -np.inf; L[idx[:n], np.arange(n)] = 0.0
    Lam = np.exp(L).sum(1).max(); i, k = np.unravel_index(np.argmax(L), L.shape); a = L[i, k]
    if i == idx[k]: return Lam, a, None, None
    y = np.concatenate([X[k:], [K[i]]]); I = log_I(y, np.log(1/tau)); d = np.abs(y[1:]-y[0])
    assert a <= I+1e-7, (a, I)
    ratio = I/np.log(max(d)/min(d[:-1])) if len(d) > 2 and max(d) > min(d[:-1]) else None
    return Lam, a, I, ratio
N = int(sys.argv[1]) if len(sys.argv) > 1 else 512
for name, K, corner in sets():
    for tau, rule, start in ((1.0, 'random', 'corner'), (1.0, 'random', 'random'), (0.5, 'near', 'random'), (0.5, 'cluster', 'corner'), (0.1, 'near', 'end'), (0.1, 'cluster', 'random'), (0.1, 'random', 'random')):
        idx = sequence(K, corner, tau, rule, start, N); assert len(set(idx)) == N
        out = []; worst = -9
        for n in (32, 64, 128, 256, 512):
            if n > N: break
            Lam, a, I, r = analyse(K, idx, n, tau); out.append('%.3g/%.3g' % (Lam, np.exp(a))); worst = max(worst, r if r is not None else -9)
        lam = [float(o.split('/')[0]) for o in out]
        print("%-30s tau %.1f %-8s start %-7s Lambda_n/a_n (n=32..%d): %s | log Lambda_n/log n at the end %.2f | max log I/log(D/Delta) %.2f"
              % (name, tau, rule, start, N, '  '.join(out), np.log(lam[-1])/np.log(N), worst), flush=True)
