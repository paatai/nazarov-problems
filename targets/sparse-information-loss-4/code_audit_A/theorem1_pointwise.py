# Hostile audit A of sparse-information-loss-4, test 1 (Theorem 1, n=1, m=3). Usage: python3 theorem1_pointwise.py
# D = R^(3)-R^(2) has the kernel (y2-y3)/((x-y1)^2+(x-y2)^2+(x-y3)^2)^2. For a random finite Carleson family S of dyadic intervals, sets E_R in R, G_R in R-2|R|
# (disjoint, chosen greedily) and random f1,f2,f3>=0 we compute the diagonal sum (2.3), Sum_R <f2>_R <f3>_R D(f1,1_{E_R},1_{G_R})(x), and compare it with A_{S,3}(f1,f2,f3)(x).
# Claims: every term is >=0 for every x, and the sum is >= c A_{S,3} on the line. Also: |v|<=Mf2, |u|<=5 Mf3 for all signs (M uncentred).
import numpy as np
rng = np.random.default_rng(3); LEV = 7; n0 = 2**LEV; h = 1./n0; OFF = 2*n0; NC = 5*n0; xc = (np.arange(NC)+.5)*h-2.   # cells of [-2,3); [0,1) are the cells OFF..OFF+n0-1
def family(kind):
    S = set()
    if kind == 'chain': S = {(k, 0) for k in range(LEV-1)}
    if kind == 'random':
        for k in range(LEV-1):
            for j in range(2**k):
                if rng.random() < .35: S.add((k, j))
        S.add((0, 0))
    if kind == 'mixed': S = {(k, 0) for k in range(LEV-1)} | {(k, 2**k-1) for k in range(LEV-1)} | {(3, 3), (4, 7), (5, 14)}
    return sorted(S, reverse=True)   # small intervals first
def cells(k, j, sh=0): a = OFF+j*2**(LEV-k)+sh*2**(LEV-k); return np.arange(a, a+2**(LEV-k))
def disjoint(S, sh):   # greedy: each interval takes the first free quarter of its cells
    used = np.zeros(NC, bool); out = {}
    for (k, j) in S:
        c = cells(k, j, sh); free = c[~used[c]]; take = free[:max(1, len(c)//4)]; assert len(take) >= max(1, len(c)//8), 'family too dense'; used[take] = True; out[(k, j)] = take
    return out
G2 = np.array([-1, 1])/np.sqrt(3)/2*h
def D(f1, E, Gs, X):   # D(f1,1_E,1_G)(x) for x in X, all integrals with 2 Gauss points per cell
    y1 = (xc[f1 > 0][:, None]+G2).ravel(); w1 = np.repeat(f1[f1 > 0], 2)*h/2; y2 = (xc[E][:, None]+G2).ravel(); y3 = (xc[Gs][:, None]+G2).ravel(); r = np.empty(len(X))
    for i, x in enumerate(X):
        a = ((x-y2)**2)[:, None]+((x-y3)**2)[None]; num = y2[:, None]-y3[None]; r[i] = np.sum(w1*np.array([np.sum(num/(a+(x-t)**2)**2) for t in y1]))*(h/2)**2
    return r
X = np.concatenate([np.linspace(.004, .996, 40), [-1.7, -1.1, -.6, -.2, 1.2, 1.9, 2.7]])
for kind in ('chain', 'random', 'mixed'):
    S = family(kind); E = disjoint(S, 0); Gm = disjoint(S, -2); worst = np.inf; mint = np.inf
    for t in range(3):
        f = [np.zeros(NC) for _ in range(3)]
        for q in f: q[OFF:OFF+n0] = rng.random(n0)**6*(rng.random(n0) < .3)*20+(.02 if t == 0 else 0)
        av = lambda q, R: q[cells(*R)].mean(); A = np.zeros(len(X)); B = np.zeros(len(X))
        for R in S:
            d = D(f[0], E[R], Gm[R], X)*av(f[1], R)*av(f[2], R); mint = min(mint, d.min()/max(d.max(), 1e-300)); B += d; k, j = R; A += av(f[0], R)*av(f[1], R)*av(f[2], R)*((X >= j*2.**-k) & (X < (j+1)*2.**-k))
        ok = A > 0; worst = min(worst, (B[ok]/A[ok]).min())
    def M(q):   # uncentred maximal function over all intervals of cells
        P = np.concatenate([[0], np.cumsum(q)]); a = np.arange(NC)[:, None]; b = np.arange(NC)[None]; av2 = np.where(b >= a, (P[1:][None]-P[:-1][:, None])/np.maximum(b-a+1, 1), 0.)
        sm = np.maximum.accumulate(av2[:, ::-1], axis=1)[:, ::-1]; sm = np.where(b >= a, sm, 0); return np.maximum.accumulate(sm, axis=0)[np.arange(NC), np.arange(NC)]
    v = np.zeros(NC); u = np.zeros(NC)
    for R in S: v[E[R]] = av(f[1], R); u[Gm[R]] = av(f[2], R)
    print(f'{kind:7s} #S={len(S):3d}: min over x of (2.3)/A_S = {worst:.4f};  min term / max term = {mint:.2e} (>=0);  max |v|/Mf2 = {np.max(v/(M(f[1])+1e-12)):.2f}, max |u|/(5 Mf3) = {np.max(u/(5*M(f[2])+1e-12)):.2f}', flush=True)
