# Curated by Paata Ivanisvili
"""Maximizers of cost_mu(K) for given K and mass M (floating point, exploration only).
State: atoms t_j (angles / 2 pi), masses m_j > 0, sum = M.  v = minimizer, computed by QR of the vectors C_k.
Step 1: multiplicative iteration m <- m |v|^2 / mean on a grid.  Step 2: clusters are merged to atoms, then ascent in (t, log m) by BFGS."""
import numpy as np, sys
from scipy.optimize import minimize
def deltahat(t, m, N):
    q = np.arange(1, N + 1); mu = (m[None, :] * np.exp(-2j * np.pi * np.outer(q, t))).sum(1)
    d = np.zeros(N + 1, complex); d[0] = 1; a = q * mu
    for k in range(1, N + 1): d[k] = -2.0 / k * np.dot(a[:k], d[k - 1::-1])
    return d
def solve(t, m, K):
    N = max(K); d = deltahat(t, m, N); X = np.zeros((N + 1, len(K) + 1), complex); X[0, 0] = 1
    for i, k in enumerate(K): X[:k + 1, i + 1] = np.conj(d[k::-1])
    Q, R = np.linalg.qr(X); e = np.zeros(len(K) + 1, complex); e[0] = 1
    al = np.linalg.solve(R.conj().T, e); return Q @ al            # coefficients of v; <v,C_0> = 1, <v,C_k> = 0
def val(v, t): return np.exp(2j * np.pi * np.outer(t, np.arange(len(v)))) @ v
def cost2(v): return float(np.vdot(v, v).real)
def design(K, M, rng, L=None, it=400, conc=.3):
    N = max(K); L = L or 6 * N; t = (np.arange(L) + rng.random()) / L; m = rng.gamma(conc, size=L) + 1e-6; m *= M / m.sum()
    for i in range(it):
        v = solve(t, m, K); a = np.abs(val(v, t)) ** 2; m = m * a ** 1.0; m *= M / m.sum()
        keep = m > 1e-9 * M; t, m = t[keep], m[keep]
    return t, m
def merge(t, m, w):
    o = np.argsort(t); t, m = t[o], m[o]; T, W = [], []; cur = [t[0]]; cm = [m[0]]
    for a, b in zip(t[1:], m[1:]):
        if a - cur[-1] < w: cur.append(a); cm.append(b)
        else: T.append(np.dot(cur, cm) / sum(cm)); W.append(sum(cm)); cur = [a]; cm = [b]
    T.append(np.dot(cur, cm) / sum(cm)); W.append(sum(cm))
    if len(T) > 1 and T[0] + 1 - T[-1] < w: T[0] = (T[0] * W[0] + (T[-1] - 1) * W[-1]) / (W[0] + W[-1]); W[0] += W[-1]; T.pop(); W.pop()
    return np.array(T), np.array(W)
def refine(t, m, K, M):
    J = len(t)
    def f(x):
        tt = x[:J]; y = x[J:]; mm = np.exp(y - y.max()); mm = mm * M / mm.sum(); v = solve(tt, mm, K); c = cost2(v); q = np.arange(len(v)); w = val(v, tt)
        dw = np.exp(2j * np.pi * np.outer(tt, q)) @ (2j * np.pi * q * v); a = np.abs(w) ** 2
        gt = 2 * mm * 2 * (np.conj(w) * dw).real / c; gm = 2 * a / c; gy = mm * (gm - np.dot(mm, gm) / M)
        return -np.log(c), -np.concatenate([gt, gy])
    r = minimize(f, np.concatenate([t, np.log(m)]), jac=True, method='BFGS', options=dict(maxiter=400, gtol=1e-10)); x = r.x
    mm = np.exp(x[J:] - x[J:].max()); return x[:J] % 1, mm * M / mm.sum()
def maximize(K, M, rng, starts=6, conc=.3):
    best = None; vals = []
    for s in range(starts):
        t, m = design(K, M, rng, conc=conc); t, m = merge(t, m, .34 / max(K)); k = m > 1e-5 * M; t, m = refine(t[k], m[k], K, M)
        for _ in range(3):                                           # add the point where |v| is largest if it is not in the support, drop tiny atoms
            v = solve(t, m, K); g = np.arange(64 * max(K)) / (64 * max(K)); a = np.abs(val(v, g)); i = a.argmax()
            if a[i] ** 2 < (np.abs(val(v, t)) ** 2).max() * (1 + 1e-6): break
            t = np.append(t, g[i]); m = np.append(m * .97, .03 * M); t, m = refine(t, m, K, M); t, m = merge(t, m, 1e-4 / max(K)); k = m > 1e-7 * M; t, m = refine(t[k], m[k], K, M)
        v = solve(t, m, K); vals.append(cost2(v))
        if best is None or vals[-1] > best[0]: best = (vals[-1], t, m, v)
    return best, sorted(vals)[::-1]
def E(M, n):
    e = [1.0]
    for q in range(1, n + 1): e.append(2 * M / q * sum(j * e[q - j] for j in range(1, q + 1)))
    return np.array(e)
def report(K, M, best, vals):
    c, t, m, v = best; n = len(K); e = E(M, n); g = np.arange(256 * max(K)) / (256 * max(K)); a = np.abs(val(v, g)); V = a.max(); o = np.argsort(t); t, m = t[o], m[o]
    at = np.abs(val(v, t)); loc = [(round(float(g[i]), 4), round(float(a[i] / V), 4)) for i in range(len(g)) if a[i] >= a[i - 1] and a[i] > a[(i + 1) % len(g)] and a[i] > .5 * V]
    print('K=%s M=%g: log cost %.4f (log D %.4f)  V/Lambda %.4f  U=V^2/c %.3f  atoms %d (max K %d)  min|v(atom)|/V %.6f' % (K, M, .5 * np.log(c), .5 * np.log((e ** 2).sum()), V / e.sum(), V * V / c, len(t), max(K), at.min() / V))
    print('   atoms (t, m/M):', [(round(float(x), 4), round(float(y / M), 4)) for x, y in zip(t, m)]); print('   local maxima of |v| above V/2:', loc)
    print('   values of cost^2 over starts:', [round(x, 5) for x in vals[:8]], flush=True)
if __name__ == '__main__':
    rng = np.random.default_rng(1); M = float(sys.argv[1])
    for a in sys.argv[2:]:
        K = [int(x) for x in a.split(',')]; b, vals = maximize(K, M, rng); report(K, M, b, vals)

# ---- better global search: periodic starts, perturbed starts, continuation in the mass ----
def local(t, m, K, M):
    """refinement with insertion of new atoms at the maximum of |v|"""
    t, m = refine(np.asarray(t, float), np.asarray(m, float), K, M); N = max(K); g = np.arange(64 * N) / (64 * N)
    for _ in range(4):
        v = solve(t, m, K); a = np.abs(val(v, g)); i = a.argmax()
        if a[i] ** 2 < (np.abs(val(v, t)) ** 2).max() * (1 + 1e-7): break
        t = np.append(t, g[i]); m = np.append(m * .95, .05 * M); t, m = refine(t, m, K, M); t, m = merge(t, m, 1e-3 / N); k = m > 1e-8 * M; t, m = refine(t[k], m[k] * M / m[k].sum(), K, M)
    return cost2(solve(t, m, K)), t, m
def lifts(K, M, rng, depth):
    """q-periodic lifts of maximizers for K_q = {k/q : q | k in K}: for a q-periodic measure cost_mu(K) = cost_mu'(K_q), mu' with the same mass"""
    out = []
    if depth <= 0: return out
    for q in range(2, max(K) + 1):
        Kq = sorted(k // q for k in K if k % q == 0)
        if Kq:
            b, _ = search(Kq, M, rng, nrand=3, depth=depth - 1); t, m = b[1], b[2]
            out.append((np.concatenate([(t + j) / q for j in range(q)]) % 1, np.concatenate([m] * q) / q))
    return out
def search(K, M, rng, prev=(), nrand=6, depth=1):
    N = max(K); cands = lifts(K, M, rng, depth)
    ps = sorted(set(list(range(1, min(N, 12) + 1)) + [k for k in K] + [d for k in K for d in range(1, k + 1) if k % d == 0]))
    for p in ps:
        t = (np.arange(p) / p + rng.random()) % 1; cands.append((t, np.full(p, M / p)))
        if p > 1: cands.append((t + rng.normal(0, .02 / p, p), rng.dirichlet(np.full(p, 2.)) * M))
    for (t, m) in prev: cands.append((t, m * M / m.sum()))
    for _ in range(nrand):
        J = rng.integers(1, min(N, 8) + 1); cands.append((rng.random(J), rng.dirichlet(np.ones(J)) * M))
    best = None; vals = []
    # cheap screening: cost of the starts, refine only the best third
    sc = sorted(((cost2(solve(t % 1, m, K)), i) for i, (t, m) in enumerate(cands)), reverse=True)
    for s, i in sc[:max(4, len(sc) // 3)]:
        try: c, t, m = local(cands[i][0] % 1, cands[i][1], K, M)
        except np.linalg.LinAlgError: continue
        vals.append(c)
        if best is None or c > best[0]: best = (c, t, m, solve(t, m, K))
    return best, sorted(vals)[::-1]
def stats(K, M, b):
    c, t, m, v = b; q = np.arange(len(v)); freq = float((q * abs(v) ** 2).sum() / c); g = np.arange(512 * max(K)) / (512 * max(K)); a = abs(val(v, g)) ** 2; V2 = a.max()
    W = float((a > V2 / 2).mean()); return V2 / c, freq, W
