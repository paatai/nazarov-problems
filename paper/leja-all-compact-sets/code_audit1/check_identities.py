# Curated by Paata Ivanisvili
# Paper audit 1 of paper/leja-all-compact-sets: independent numerical test of Lemma 2.2, Lemma 2.3, (2.5), Proposition 3.1, Lemma 3.2, (3.6), (3.7).
# Random separated points, points on concentric circles, and greedy (Leja) points of finite sets; all matrices are solved directly.
import numpy as np
rng = np.random.default_rng(7)
def data(x, delta):
    n = len(x) - 1; eps = delta**2/100; lam = np.log(10/delta)
    D = np.abs(x[:, None] - x[None, :]); np.fill_diagonal(D, eps); k = -np.log(D)
    pi = np.zeros((n + 1, n + 1)); c = np.zeros(n + 1)
    for s in range(n):
        S = np.arange(s + 1, n + 1); m = len(S); A = np.ones((m + 1, m + 1)); A[m, m] = 0; A[:m, :m] = k[np.ix_(S, S)]
        r = np.linalg.solve(A, np.append(k[s, S], 1.0)); pi[s, S] = r[:m]; c[s] = -r[m]
    lamv = np.array([k[s, s] + c[s] - pi[s] @ k[:, s] for s in range(n)])
    P = np.eye(n + 1)
    for l in range(n + 1):
        for t in range(l + 1, n + 1): P[l, t] = P[l, l:t] @ pi[l:t, t]
    return n, lam, k, pi, c, lamv, P
def test(x, delta, leja_tau=None, K=None):
    n, lam, k, pi, c, L, P = data(x, delta); e = {}
    e['min pi'] = min(pi[s, s+1:].min() for s in range(n)); e['c in [0,2lam]'] = (c[:n].min(), c[:n].max()/(2*lam)); e['lam_s/lam'] = (L.min()/lam, L.max()/lam)
    G = lambda s, l: k[s, l] + c[s] - pi[s] @ k[:, l]
    e['2.3a'] = max([abs(L[t]*P[l, t] - G(t, l)) for t in range(1, n) for l in range(t)] + [0])
    j = int(rng.integers(0, n)); p = P[j]
    e['2.3b'] = max(abs(p[j:n] @ c[j:n] - np.log(abs(x[j]-x[n])/np.exp(-2*lam))), abs((p[j:n]**2) @ L[j:n] - 2*np.log(abs(x[j]-x[n])/np.exp(-2*lam))))
    if K is None: M = rng.normal(size=n+1)*3; q = rng.normal(size=n+1)*3
    else: M = np.array([np.log(np.max(np.prod(np.abs(K[:, None] - x[None, :t]), axis=1))) if t else 0. for t in range(n+1)]); q = np.zeros(n+1)
    h = np.array([M[t] + q + k[:t].sum(0) for t in range(n+1)])
    rhs = h[n, n] + sum(p[t]*(L[t] - (n-t)*c[t] + h[t, t] - pi[t] @ h[t]) for t in range(j, n)); e['3.2'] = abs(h[n, j] - rhs)
    nu = np.zeros((n+1, n+1)); nu[j, j] = 1
    for t in range(j, n): nu[t+1] = nu[t] + p[t]*pi[t]; nu[t+1, t] -= p[t]
    a, b = sorted(rng.choice(np.arange(j, n+1), 2, replace=False)) if n - j >= 1 else (j, n)
    r = nu[a] @ h[a] + sum(p[t]*(pi[t] @ h[t] - h[t, t]) for t in range(a, b)) + sum(p[t]*(L[t]*P[l, t] - c[t]) for t in range(a, b) for l in range(a, t)); e['3.3'] = abs(nu[b] @ h[a] - r)
    if K is not None:
        H = max(h[t, i] for t in range(1, n+1) for i in range(t)); ell = np.log(1/leja_tau)
        e['3.2 lemma: max h/H'] = max(h[t, i] for t in range(n+1) for i in range(t, n+1))/H
        e['3.7 slack'] = H + ell*p[a:b].sum() + sum((t-a)*p[t]*c[t] for t in range(a, b)) - sum(p[t]*L[t]*P[l, t] for t in range(a, b) for l in range(a, t))
        e['3.6 slack'] = ell + sum(p[t]*(4*lam + ell - (n-t)*c[t]) for t in range(j, n)) - h[n, j]; e['H/(lam log^2 n)'] = H/(lam*np.log(n)**2)
    return e
worst = {}
def upd(e, tag):
    for a, v in e.items(): worst.setdefault((tag, a), []).append(v)
for _ in range(60):
    n = int(rng.integers(3, 40)); x = []
    while len(x) < n + 1:
        z = 0.5*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        if all(abs(z - y) > 0.02 for y in x): x.append(z)
    x = np.array(x); D = np.abs(x[:, None]-x[None, :]) + 9*np.eye(n+1); upd(test(x, D.min()), 'random')
for _ in range(25):
    N = 1500; typ = rng.integers(3)
    K = [0.5*np.sqrt(rng.random(N))*np.exp(2j*np.pi*rng.random(N)), 0.5*np.exp(2j*np.pi*rng.random(N)), rng.random(N) + 0j][typ]; K = K/ (np.abs(K[:, None]-K[None, :]).max())
    tau = [1.0, 0.5, 0.05][rng.integers(3)]; n = 60; x = [K[rng.integers(N)]]; w = np.abs(K - x[0])
    for t in range(n): i = rng.choice(np.nonzero(w >= tau*w.max())[0]); x.append(K[i]); w = w*np.abs(K - K[i])
    x = np.array(x); D = np.abs(x[:, None]-x[None, :]) + 9*np.eye(n+1); upd(test(x, D.min(), tau, K), 'leja')
for (tag, a), v in worst.items():
    v = np.array(v); print(f"{tag:7s} {a:22s} min {np.min(v):.3e}  max {np.max(v):.3e}")
