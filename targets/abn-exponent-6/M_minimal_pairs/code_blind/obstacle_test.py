# Curated by Paata Ivanisvili
# Sanity test (floating point) of Proposition 1 and of the measure bound: W >= 0, Lambda W >= pi f, complementarity, on a grid; f = min{M, max(-g, e-X)} off S, f = M on S, e = Delta/2 (X_S-1).
import numpy as np
rng = np.random.default_rng(5); n = 1500; bad = 0; ratio = 0; pos = 0
def lam(h):
    k = np.arange(1, n); c = 1/(np.pi*h)*np.concatenate([[0.], 1/k**2.]); A = -c[np.abs(np.subtract.outer(np.arange(n), np.arange(n)))]; np.fill_diagonal(A, 2/(np.pi*h)*(np.pi**2/6)); return A
for trial in range(60):
    N = rng.integers(2, 6); L = 10**rng.uniform(-1.2, 0, N); G = 10**rng.uniform(-1, .8, N-1); S = []; x = 0
    for i in range(N): S.append((x, x+L[i])); x += L[i]+(G[i] if i < N-1 else 0)
    M = 1.; g = 10**rng.uniform(-.7, .5); X = g*(1+rng.integers(0, 2)*rng.uniform(0, 1)); De = 10**rng.uniform(-1, 1.3)
    pad = 1.5*sum(L)*((g+M)/g)*np.sqrt((X+M+De)/(X+M))/2+.3; lo, hi = -pad, x+pad; h = (hi-lo)/n; t = lo+h*(np.arange(n)+.5); inS = np.zeros(n, bool)
    for a, b in S: inS |= (t > a) & (t < b)
    if any(((t > a) & (t < b)).sum() < 3 for a, b in S): continue
    A = lam(h); u = np.zeros(n); u[inS] = np.linalg.solve(A[np.ix_(inS, inS)], np.ones(inS.sum())); XS = 1-A @ u; e = np.where(inS, 0, De/2*(XS-1)); f = np.where(inS, M, np.minimum(M, np.maximum(-g, e-X)))
    act = f > 0
    for it in range(100):                       # active set method for min(W, Lambda W-pi f) = 0
        W = np.zeros(n); W[act] = np.linalg.solve(A[np.ix_(act, act)], np.pi*f[act]); new = np.where(act, W > 0, (A @ W-np.pi*f) < 0)
        if (new == act).all(): break
        act = new
    Z = act; edges = np.flatnonzero(np.diff(np.concatenate([[0], Z.astype(int), [0]]))); comp = list(zip(edges[::2], edges[1::2])); ok = all(inS[a:b].any() for a, b in comp); mS = inS.sum()*h; et = f+g; y = np.linspace(1e-3, 60, 60001); a = (np.arange(400)+.5)/400*(g+M); me = np.array([(et > q).sum()*h for q in a]); E = np.array([np.minimum(yy*mS, me).mean()*(g+M) for yy in y[::60]]); zeta = y[::60][np.flatnonzero(g*y[::60]*mS <= E)].max()
    pos += 1; bad += not ok; ratio = max(ratio, Z.sum()*h/mS/zeta)
print('cases', pos, 'cases with a component of {W>0} without a component of S:', bad, ' largest |Z|/(zeta|S|) = %.3f' % ratio)
