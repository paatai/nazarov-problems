# Curated by Paata Ivanisvili
# Conformal type of the half-plane {u>0} with every gap of K={0} u {x_n} folded at its centre (near the end that belongs to K).
# Local network: boxes (n,j) = half-annulus e^{-j-1}<|z-x_n|<e^{-j} around x_n (j >= t_n = log 1/g_n), and the half-annuli around 0 for |z| > gap size.
# Resistance between the coarse scale and the scale e^{-T}: bounded as T grows if the surface is hyperbolic, unbounded if it is parabolic.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def resistance(xs, T, two_sided=False):
    # nodes: L_j, R_j (left and right quarter of the half-annulus j around 0); (n,j,side) quarter-annuli around x_n
    idx, E = {}, []
    def nd(k): return idx.setdefault(k, len(idx))
    q = np.pi / 2                                                     # quarter annulus: angle q, log-width 1
    def add(a, b, c): E.append((nd(a), nd(b), c))
    N = len(xs); g = xs[:-1] - xs[1:]; t = np.floor(np.log(1 / g)).astype(int); lev = np.floor(np.log(1 / xs)).astype(int)
    for j in range(0, T):
        add(('L', j), ('R', j), 1 / q)
        if j + 1 < T: add(('L', j), ('L', j + 1), q); add(('R', j), ('R', j + 1), q)
    sides = (1, -1) if two_sided else (1,)
    for sg in sides:
        S = 'R' if sg == 1 else 'L'
        for n in range(N - 1):                                        # gap n between x_{n+1} and x_n; discs around x_n start at the scale t_n
            tn = t[n]
            if tn >= T: break
            add((S, min(lev[n], T - 1)), (sg, n, tn, 'l'), 1.); add((S, min(lev[n], T - 1)), (sg, n, tn, 'r'), 1.)
            for j in range(tn, T):
                add((sg, n, j, 'l'), (sg, n, j, 'r'), 1 / q)
                if j + 1 < T:
                    for s in 'lr': add((sg, n, j, s), (sg, n, j + 1, s), q)
                if n > 0 and j >= t[n - 1]: add((sg, n, j, 'r'), (sg, n - 1, j, 'l'), 1 / q * 2)   # gap n-1 is folded: right of x_n = left of x_{n-1}
    first = 1
    for j in range(int(t[0]), T):                                     # the long gap: right of x_0 is glued to the other side of 0 (or to -x_0)
        add((1, 0, j, 'r'), ('L', j) if not two_sided else (-1, 0, j, 'r'), 1 / q * 2)
    n = len(idx); a = np.array([(i, k) for i, k, _ in E]); c = np.array([w for *_, w in E])
    A = sp.coo_matrix((c, (a[:, 0], a[:, 1])), shape=(n, n)); A = (A + A.T).tocsr(); L = sp.diags(np.asarray(A.sum(1)).ravel()) - A
    top = {idx[('L', 0)], idx[('R', 0)]}; bot = {i for k, i in idx.items() if (k[1] if k[0] in ('L', 'R') else k[2]) == T - 1}
    free = np.array([i for i in range(n) if i not in top and i not in bot]); b = np.zeros(n); b[list(top)] = 1
    x = b.copy(); x[free] = sl.spsolve(L[free][:, free].tocsc(), -(L[free] @ b)); return 1 / (x @ (L @ x))
for name, f, two in (("one side, exp(-sqrt n)", lambda n: np.exp(-np.sqrt(n)), False), ("two sides, exp(-sqrt n)", lambda n: np.exp(-np.sqrt(n)), True), ("one side, exp(-n)", lambda n: np.exp(-1. * n), False)):
    out = []
    for T in (10, 20, 40):
        nmax = {"one side, exp(-sqrt n)": T * T, "two sides, exp(-sqrt n)": T * T, "one side, exp(-n)": min(T, 700)}[name]
        out.append(resistance(f(np.arange(2, nmax + 3)), T, two))
    print(name, " resistance for T=10,20,40:", np.round(out, 3))

# Reduced model for one side, exp(-n^kappa), 0<kappa<1: the flat quarter-plane (n,t) in the coordinates sigma = log(tau), tau = log|(n,t)|, and theta, 0<theta<pi/2.
# The outer electrode is the closed curve tau=tmax together with kappa*tmax<tau<tmax on the side theta=pi/2. Metric |d tau|/tau: resistance <= (pi/4)/log(1/kappa)^2 (1.635 for kappa=1/2).
# The side theta=0 at tau is identified with the side theta=pi/2 at kappa*tau (kappa=1/2: n=T^2 with t=T); in sigma this is a shift by p nodes, and the nodes are merged.
def model(kappa, tmax, p=12, m=24, t0=2.0):
    shift = p if kappa < 1 else 0; h = np.log(1 / kappa) / p if kappa < 1 else np.log(2) / p
    nt = int(round(np.log(tmax / t0) / h)); k = np.pi / 2 / m; tau = t0 * np.exp(h * np.arange(nt + 1)); par = np.arange((nt + 1) * (m + 1)); id = lambda i, j: i * (m + 1) + j
    for i in range(nt + 1): par[id(i, 0)] = id(i - shift, m) if i >= shift else id(0, 0)     # below the first level: inner electrode
    E = []
    for i in range(nt + 1):
        for j in range(m + 1):
            w = 1. if 0 < j < m else .5
            if i < nt: E.append((par[id(i, j)], par[id(i + 1, j)], w * k / (h * np.sqrt(tau[i] * tau[i + 1]))))
            if j < m: E.append((par[id(i, j)], par[id(i, j + 1)], h * tau[i] / k * (1. if 0 < i < nt else .5)))
    n = len(par); a = np.array([e[:2] for e in E]); c = np.array([e[2] for e in E]); A = sp.coo_matrix((c, (a[:, 0], a[:, 1])), shape=(n, n)); A = (A + A.T).tocsr(); A.setdiag(0)
    L = sp.diags(np.asarray(A.sum(1)).ravel()) - A; top = {par[id(0, j)] for j in range(m + 1)}; bot = {par[id(nt, j)] for j in range(m + 1)} | {par[id(i, m)] for i in range(nt - shift, nt + 1)}
    free = np.array([q for q in np.unique(par) if q not in top and q not in bot]); b = np.zeros(n); b[list(top)] = 1; x = b.copy(); x[free] = sl.spsolve(L[free][:, free].tocsc(), -(L[free] @ b)); return 1 / (x @ (L @ x))
for kappa in (.5, .8, 1.):
    print("model, kappa=%.1f: resistance between tau=2 and tau=8,32,128,512,2048:" % kappa, np.round([model(kappa, T) for T in (8, 32, 128, 512, 2048)], 4))
