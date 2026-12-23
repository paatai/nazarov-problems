# Curated by Paata Ivanisvili
# Sanity check (evidence, not a proof) of the abstract core of Proposition 3.2, (3.3), of arXiv:2612.32079v1, n = 1:
#   data: a measure sigma on a dyadic tree of depth m, a superadditive w0(Q) with D(Q) w0(Q) <= 1, D(Q) = sum_{A >= Q} sigma(A)/l(A)^2;
#   scalars a_{P,Q} (Q <= P) with |a_{P,Q}| <= sigma(P) l(P)^-2 l(Q) sqrt(w0(Q)) for P != Q                       [this is (3.8)]
#   and   sum_{Q <= S} |sum_{Q <= P <= S} a_{P,Q}|^2 <= sigma(S)  for every S                                         [this is (3.6)].
#   Question: is   sup ( sum_Q |sum_{P >= Q} a_{P,Q} f_P|^2 )^(1/2) / ||f||_{L^2(sigma)}   bounded independently of m ?
# For given sigma, w0 the supremum is increased by alternating: f (top singular vector) <-> a (a second order cone program, linearized objective).
import numpy as np, cvxpy as cp, sys, time
rng = np.random.default_rng(7)

def tree(m, kind):
    s = [np.array([1.0])]
    for j in range(m):
        p = s[-1]; N = len(p)
        if kind == 'uniform': u = np.full(N, .5)
        elif kind == 'random': u = rng.beta(.3, .3, N)*.98+.01
        elif kind == 'light': u = np.where(rng.random(N) < .5, .05, .95)
        elif kind == 'chain': u = np.full(N, .5); u[0] = .12             # mass decreasing towards the left end point
        elif kind == 'chain2': u = np.full(N, .5); u[0] = .9
        else: u = np.where(np.arange(N) % 2 == 0, .15, .6)
        s.append(np.stack([p*u, p*(1-u)], 1).ravel())
    return s

def from_params(th):            # th: list of arrays of splitting ratios (logits), one per generation
    s = [np.array([1.0])]
    for t in th: u = .5+.48*np.tanh(t); s.append(np.stack([s[-1]*u, s[-1]*(1-u)], 1).ravel())
    return s

def solve(m, kind, iters, T0, starts=2):
    s = from_params(kind) if isinstance(kind, list) else tree(m, kind); D = [s[0].copy()]
    for j in range(1, m+1): D.append(np.repeat(D[-1], 2)+s[j]*4.0**j)
    w0 = [1/D[0]]
    for j in range(1, m+1):
        q = 1/D[j]; r = q.reshape(-1, 2); sh = (r/r.sum(1, keepdims=True)).ravel(); w0.append(np.minimum(q, sh*np.repeat(w0[-1], 2)))
    nodes = [(j, i) for j in range(m+1) for i in range(2**j)]; pairs = [(j, i, k) for j, i in nodes for k in range(j+1)]    # Q=(j,i), P = ancestor of generation k
    ix = {p: t for t, p in enumerate(pairs)}; nQ = len(nodes); Qi = {q: t for t, q in enumerate(nodes)}
    ub = np.array([1e9 if k == j else s[k][i >> (j-k)]*4.0**k*2.0**-j*np.sqrt(w0[j][i]) for j, i, k in pairs])
    a = cp.Variable(len(pairs)); c = cp.Parameter(len(pairs)); fin = np.where(ub < 1e8)[0]
    cons = [cp.abs(a[fin]) <= ub[fin]]
    import scipy.sparse as sp
    for S in nodes:
        rows, cols = [], []; r = 0
        for j in range(S[0], m+1):
            for i in range(S[1] << (j-S[0]), (S[1]+1) << (j-S[0])):
                for k in range(S[0], j+1): rows.append(r); cols.append(ix[(j, i, k)])
                r += 1
        cons.append(cp.norm(sp.csr_matrix((np.ones(len(rows)), (rows, cols)), (r, len(pairs)))@a) <= np.sqrt(s[S[0]][S[1]]))
    prob = cp.Problem(cp.Maximize(c@a), cons)
    # orthonormal basis: leaves; average map f -> f_P
    n = 2**m; A = np.zeros((nQ, n))
    for t, (j, i) in enumerate(nodes): A[t, i << (m-j):(i+1) << (m-j)] = np.sqrt(s[m][i << (m-j):(i+1) << (m-j)])/s[j][i]
    pq = np.array([Qi[(j, i)] for j, i, k in pairs]); pp = np.array([Qi[(k, i >> (j-k))] for j, i, k in pairs])
    best = 0
    for start in range(starts):
        f = np.abs(rng.normal(size=n)) if start == 0 else rng.normal(size=n); f /= np.linalg.norm(f); g = rng.normal(size=nQ); last = 0
        for it in range(iters):
            F = A@f; c.value = g[pq]*F[pp]
            try: prob.solve(solver=cp.CLARABEL); av = a.value
            except cp.error.SolverError: break
            if av is None or prob.status != 'optimal': break           # (only solutions reported as optimal are used)
            M = np.zeros((nQ, nQ)); M[pq, pp] = av; U, sv, Vt = np.linalg.svd(M@A, full_matrices=False); f = Vt[0]; g = U[:, 0]
            if sv[0] < last*(1+1e-3): break
            last = sv[0]
            if time.time() > T0: break
        best = max(best, last)
    return best

if __name__ == '__main__':
    t0 = time.time(); budget = float(sys.argv[1]); mm = int(sys.argv[2])
    for kind in ('uniform', 'random', 'light', 'chain', 'chain2', 'alt'):
        res = []
        for m in range(1, mm+1):
            res.append(round(float(max(solve(m, kind, 12, t0+budget) for _ in range(1 if kind in ('uniform', 'chain', 'chain2', 'alt') else 2))), 3))
            if time.time()-t0 > budget: break
        print('%-8s norm for depth m=1..%d: %s   (%.0f s)' % (kind, len(res), res, time.time()-t0)); sys.stdout.flush()
    # adversarial sigma: hill climbing over all splitting ratios
    for m, n_ev in ((3, 250), (4, 200), (5, 120), (6, 60)):
        th = [rng.normal(size=2**j)*.8 for j in range(m)]; best = solve(m, th, 5, 1e18, 1)
        for ev in range(n_ev):
            if time.time()-t0 > 2*budget: break
            j = rng.integers(0, m); new = [t.copy() for t in th]; mask = rng.random(2**j) < max(.3, 1/2**j); new[j] = new[j]+mask*rng.normal(size=2**j)*rng.choice([.2, .8, 2.])
            v = solve(m, new, 5, 1e18, 1)
            if v > best: best, th = v, new
        print('adversarial sigma, depth %d: %.3f   (%.0f s)' % (m, best, time.time()-t0)); sys.stdout.flush()
