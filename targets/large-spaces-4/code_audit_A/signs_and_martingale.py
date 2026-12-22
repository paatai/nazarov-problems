# Curated by Paata Ivanisvili
# (1) Lemma 4.1 of the report: signs for hypergraphs without short cycles.  (2) Small examples for one sign vector.
# (3) The random walk of Proposition 3 for an ellipsoid with L(K) > 2/c.
import itertools
import numpy as np
from scipy.optimize import nnls, minimize
rng = np.random.default_rng(3)

# (1) random n-uniform hypergraph, edges added only if no Berge cycle of length <= g appears
def big_girth(M, n, g, tries):
    edges, inc = [], [[] for _ in range(M)]
    def near(v, depth):                # vertices at hypergraph distance <= depth
        seen, fr = {v}, {v}
        for _ in range(depth):
            fr = {x for u in fr for k in inc[u] for x in edges[k]} - seen; seen |= fr
        return seen
    for _ in range(tries):
        E = [int(x) for x in rng.choice(M, n, replace=False)]
        if any(y in near(x, g - 1) for i, x in enumerate(E) for y in E[i + 1:]): continue
        for x in E: inc[x].append(len(edges))
        edges.append(E)
    return edges, inc

def signs(b, edges, inc, eps, n):
    W = b > eps / (2 * np.sqrt(n)); s = np.zeros(len(b)); done = set()
    for root in np.where(W)[0]:
        if s[root]: continue
        s[root] = 1; st = [root]
        while st:
            u = st.pop()
            for k in inc[u]:
                if k in done: continue
                done.add(k); F = [x for x in edges[k] if W[x]]
                part = s[u] * b[u]
                for x in F:
                    if x == u: continue
                    assert s[x] == 0, 'cycle'
                    s[x] = -1 if part > 0 else 1; part += s[x] * b[x]; st.append(x)
    s[s == 0] = 1
    return s
n, eps = 16, 0.5                       # n = 4/eps^2
edges, inc = big_girth(6000, n, 6, 6000)
worst = 0
for t in range(300):
    k = int(rng.integers(1, 5)); b = np.zeros(6000)   # weights on few edges and their neighbours, or spread
    if t % 3: 
        E0 = [edges[i] for i in rng.choice(len(edges), k)]
        for E in E0:
            for x in E:
                b[x] = rng.uniform(0.2, 1)
                for kk in inc[x]:
                    for y in edges[kk]: b[y] = max(b[y], rng.uniform(0, 1))
    else: b = np.abs(rng.normal(size=6000)) ** 4
    b /= np.linalg.norm(b)
    if (b > eps / (2 * np.sqrt(n))).sum() > 4 * n / eps ** 2: raise SystemExit('W too large')
    try: s = signs(b, edges, inc, eps, n)
    except AssertionError: print('cycle inside W (girth too small for this b), skipped'); continue
    worst = max(worst, max(abs((s[E] * b[E]).sum()) for E in map(np.array, edges)))
print('Lemma 4.1: %d edges, n=%d, eps=%.1f: max discrepancy %.3f <= eps sqrt(n) = %.1f' % (len(edges), n, eps, worst, eps * np.sqrt(n)))

# (2) one sign vector (N = 1): a hypergraph that is not 2-colourable, K = conv{+- s^b b} with the best signs for each b.
# d = L = 1, and sup_b min_s max_E |sum_E s_j b_j| / sqrt(n) is the eps of Theorem 2.
def eps_of(edges, m):
    n = len(edges[0]); A = np.zeros((len(edges), m))
    for i, E in enumerate(edges): A[i, list(E)] = 1
    S = np.array([(1,) + s for s in itertools.product((1, -1), repeat=m - 1)], float)
    assert all((np.abs(A @ s) == n).any() for s in S), '2-colourable'
    f = lambda b: np.abs((S * np.abs(b)) @ A.T).max(axis=1).min() / np.linalg.norm(b) / np.sqrt(n)
    best = 0
    for t in range(60):
        b = np.abs(rng.normal(size=m)) ** rng.uniform(0.2, 3) + 1e-3
        r = minimize(lambda b: -f(b), b, method='Nelder-Mead', options=dict(maxiter=6000, xatol=1e-8, fatol=1e-10))
        best = max(best, -r.fun)
    return best
C = lambda m: [(i, (i + 1) % m) for i in range(m)]
fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
print('N = 1: odd cycle C_5: eps = %.4f, C_7: %.4f (2^(-1/2) = 0.7071), Fano plane: %.4f' % (eps_of(C(5), 5), eps_of(C(7), 7), eps_of(fano, 7)))

# (3) K = A(B_2^2), rows of A: c (cos(pi j/m), sin(pi j/m)), c = (2/m)^(1/2); N(x) = |A^T x|, a = m^(-1/2)(1,...,1)
for m, Lam in ((18, 7.0), (40, 16.0)):
    c = np.sqrt(2 / m); j = np.arange(m); A = c * np.c_[np.cos(np.pi * j / m), np.sin(np.pi * j / m)]
    a = np.full(m, m ** -0.5); L = 1 / (np.sqrt(2) * np.sin(np.pi / (2 * m)))
    assert Lam < L and Lam >= 2 / c - 1e-9 and np.allclose(A.T @ A, np.eye(2))
    N = lambda x: np.linalg.norm(A.T @ x)
    def btau(tau):                     # b >= 0, sum a_j b_j = 1, N(tau b) minimal (penalized nonnegative least squares)
        P = 1e4; M = np.vstack([A.T * tau, P * a]); y = np.r_[0, 0, P]
        b, _ = nnls(M, y); b /= a @ b
        assert N(tau * b) < 1 / Lam + 1e-9
        return b
    tot, mx, Dm, runs, cache, steps = 0.0, 0.0, 0.0, 400, {}, 0
    for rr in range(runs):
        v = np.array([np.cos(np.pi / m * (m - 0.5) + np.pi / 2), np.sin(np.pi / m * (m - 0.5) + np.pi / 2)])
        tau = np.where(A @ v >= 0, 1.0, -1.0); D = np.zeros(m); T = 0.0; W = tau * a
        while T < Lam:
            key = tau.tobytes()
            if key not in cache: cache[key] = btau(tau)
            b = cache[key]; sig = (b / a).sum(); t = 1 / sig; assert 0 < t <= 1 + 1e-12
            k = rng.choice(m, p=b / (a * sig)); D = D - 2 * t * tau * b
            tau = tau.copy(); tau[k] *= -1; Wn = tau * a - D
            tot += N(Wn - W) ** 2; W = Wn; T += t; steps += 1
            mx = max(mx, N(W)); Dm = max(Dm, N(D))
    print('m=%d c=%.3f L(K)=%.2f Lambda=%.1f: max N(W)=%.2f <= 4, max N(D)=%.2f <= 3, sum E N(dW)^2 = %.3f >= c^2 Lambda = %.3f; mean number of steps %.0f'
          % (m, c, L, Lam, mx, Dm, tot / runs, c * c * Lam, steps / runs))
