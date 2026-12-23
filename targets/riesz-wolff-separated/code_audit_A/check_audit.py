# Curated by Paata Ivanisvili
# Hostile audit A of riesz-wolff-separated: independent numerical checks (evidence only, not used in any proof).
#  (1) depth-3 trees with irregular positions, unequal masses and varying branching: sum ||T_P||^2, cross terms, ||S||^2 / E_t
#  (2) decay of the normalized cross terms of Lemma 4 with n, compared with omega(n)
#  (3) Lemma 3: single-cell energies for irregular positions, and the direct lower bound (half-space argument of the audit)
#  (4) example (b): theta_k, size conditions, density ratios
# usage: OMP_NUM_THREADS=2 nice -n 10 python3 check_audit.py
import numpy as np

def grid_children(m, d, rng, jitter):
    # m^d points near a grid in [-1/2,1/2]^d, spacing 1/m, jitter < 1 keeps separation >= (1-jitter)/m
    g = (np.arange(m)+0.5)/m-0.5
    P = np.stack(np.meshgrid(*[g]*d, indexing='ij'), -1).reshape(-1, d)
    return P+jitter*(rng.random(P.shape)-0.5)/m

def diam(X):
    if len(X) > 1500:                          # the diameter is attained at extreme points; use a direction net
        rng = np.random.default_rng(0)
        U = rng.normal(size=(400, X.shape[1])); U /= np.linalg.norm(U, axis=1)[:, None]
        pr = X@U.T
        idx = np.unique(np.concatenate([pr.argmax(0), pr.argmin(0)]))
        X = X[idx]
    return np.sqrt(((X[:, None]-X[None])**2).sum(-1).max())

def build(ms, d, s, rng, jitter, A):
    # returns points (leaves), masses, and for every level k the label of the level-k cell of every point (level 0 = root)
    X = np.zeros((1, d)); M = np.ones(1); size = 1.0; labels = [np.zeros(1, int)]
    for k, m in enumerate(ms):
        n = m**d
        newX, newM, newlab = [], [], [[] for _ in labels]
        for i in range(len(X)):
            c = grid_children(m, d, rng, jitter)*size
            w = rng.uniform(0, A, n); w = np.minimum(w/w.sum(), A/n); w /= w.sum()
            newX.append(X[i]+c); newM.append(M[i]*w)
            for q in range(len(labels)):
                newlab[q].append(np.full(n, labels[q][i]))
        X = np.concatenate(newX); M = np.concatenate(newM)
        labels = [np.concatenate(l) for l in newlab]+[np.arange(len(X))]
        size *= (n**(-1/s))                     # equal densities if the masses were equal
    return X, M, labels

def fields(X, M, labels, s, chunk=150):
    # T_k(x) = sum over y in the level-k cell of x but not in the level-(k+1) cell of x of K(x-y) m_y
    N, d = X.shape; L = len(labels)-1
    T = np.zeros((L, N, d))
    for a in range(0, N, chunk):
        b = min(N, a+chunk)
        diff = X[a:b, None]-X[None]
        r2 = (diff**2).sum(-1); r2[r2 == 0] = np.inf
        ker = diff*(r2**(-(s+1)/2)*M[None])[..., None]
        lev = sum((labels[k][a:b, None] == labels[k][None]).astype(np.int8) for k in range(L+1))-1   # deepest common level
        for k in range(L):
            T[k, a:b] = np.where((lev == k)[..., None], ker, 0).sum(1)
    return T

def energies(X, M, labels, s):
    L = len(labels)-1; E = np.zeros(L)
    for k in range(L):
        lab = labels[k]; order = np.argsort(lab, kind='stable'); u, st = np.unique(lab[order], return_index=True)
        for i, a in enumerate(st):
            idx = order[a:(st[i+1] if i+1 < len(st) else None)]
            mu = M[idx].sum(); E[k] += (mu/diam(X[idx])**s)**2*mu
    return E

print('(1) trees of depth 3 (or 2): diagonal and cross terms')
for d, s, ms in ((3, 1.5, (3, 3, 2)), (3, 1.5, (2, 3, 3)), (3, 2.0, (3, 3, 2)), (3, 1.2, (3, 3, 2)), (4, 2.0, (2, 2, 2)), (4, 2.5, (3, 3)), (4, 2.0, (3, 3)), (3, 1.5, (4, 4)), (3, 1.5, (5, 4))):
    for A, jit in ((1.0001, 0.0), (3.0, 0.8)):
        rng = np.random.default_rng(int(1000*s)+17*len(ms)+d)
        X, M, lab = build(ms, d, s, rng, jit, A)
        T = fields(X, M, lab, s); E = energies(X, M, lab, s); L = len(E)
        G = np.array([[(M*(T[i]*T[j]).sum(1)).sum() for j in range(L)] for i in range(L)])
        diag = np.trace(G); S2 = G.sum()
        print(f'  d={d} s={s} m={ms} A={A:.0f} jitter={jit}: points={len(X)}  sum||T_P||^2/E={diag/E.sum():.3f}  cross/diag={(S2-diag)/diag:+.3f}  ||S||^2/E={S2/E.sum():.3f}  by level ||T_k||^2/E_k={np.round(np.diag(G)/E,2)}', flush=True)

print('(2) Lemma 4 for Q = child of P: mean and max over children of the oscillation of T_P on a ball of radius c_1/(4m) around the child, divided by D(P)')
def omega(n, d, s):
    h = 1.0 if s+1 < d-1e-12 else (1+np.log(n) if abs(s+1-d) < 1e-12 else n**((s+1-d)/d))
    return n**(-1/d)*h
for d, s in ((3, 1.5), (3, 2.0), (3, 2.5), (4, 2.0)):
    out = []
    for m in ((3, 5, 8, 12, 16, 22) if d == 3 else (3, 4, 6, 8, 10)):
        rng = np.random.default_rng(m); n = m**d; jit = 0.3
        c = grid_children(m, d, rng, jit); w = rng.uniform(0, 3, n); w = np.minimum(w/w.sum(), 3/n); w /= w.sum()
        D = 1/diam(c)**s; rad = 0.25*(1-jit)/m   # (B2): child diameter <= half of the separation (1-jitter)/m
        osc = []
        for i in rng.permutation(n)[:150]:
            y = np.delete(c, i, 0); wy = np.delete(w, i)
            pts = c[i]+rad*np.vstack([np.eye(d), -np.eye(d)])
            v = np.array([((p-y)*((((p-y)**2).sum(1))**(-(s+1)/2)*wy)[:, None]).sum(0) for p in pts])
            osc.append(np.sqrt(((v[:, None]-v[None])**2).sum(-1)).max()/D)
        out.append((n, np.mean(osc), np.max(osc), np.max(osc)/omega(n, d, s)))
    print(f'  d={d} s={s}: '+'  '.join(f'n={n}: mean {a:.3f} max {b:.3f} (max/omega {q:.2f})' for n, a, b, q in out), flush=True)

print('(3) Lemma 3: ||T_P||^2/(D^2 mu) for one cell; irregular shapes; half-space lower bound')
for d, s in ((3, 1.5), (3, 2.0), (4, 2.0), (3, 2.9), (3, 0.2)):
    res = []
    for trial in range(6):
        rng = np.random.default_rng(100+trial); m = 7 if d == 3 else 4
        c = grid_children(m, d, rng, 0.9)
        if trial == 1: c = c*np.array([1]+[0.25]*(d-1))                      # elongated cell
        if trial == 2: c = c[(np.abs(c[:, 0]) > 0.25)]                        # two separated slabs
        if trial == 3: c = c[(c**2).sum(1) > 0.35**2]                         # shell
        if trial == 4: c = c[(np.abs(c[:, :2]) > 0.2).all(1)]                 # four columns
        n = len(c); w = rng.uniform(0, 3, n); w /= w.sum()
        df = c[:, None]-c[None]; r2 = (df**2).sum(-1); np.fill_diagonal(r2, np.inf)
        F = (df*(r2**(-(s+1)/2)*w[None])[..., None]).sum(1); dm = diam(c)
        val = (w*(F**2).sum(1)).sum()*dm**(2*s)
        best = 0
        for e in np.vstack([np.eye(d), rng.normal(size=(20, d))]):
            e = e/np.linalg.norm(e); pr = c@e; o = np.argsort(pr); t = pr[o][np.searchsorted(np.cumsum(w[o]), 0.5)]
            up = pr > t; mu2 = w[up].sum()
            I = (w[up]*(F[up]@e)).sum()                                      # = int_{E2} <T_P,e> dmu, only pairs across the hyperplane count
            J = (w[up][:, None]*w[~up][None]*(pr[up][:, None]-pr[~up][None])*r2[np.ix_(up, ~up)]**(-(s+1)/2)).sum()
            best = max(best, I**2/mu2*dm**(2*s))
        res.append((val, best, J/I))
    print(f'  d={d} s={s}: '+'  '.join(f'{v:.2f}>={b:.2f}' for v, b, _ in res)+f'   (antisymmetry identity: max |ratio-1| = {max(abs(r-1) for _,_,r in res):.1e})', flush=True)

print('(4) example (b): d=3, s=1.5')
d, s = 3, 1.5; l = 1.0; mu = 1.0; ok = True; rows = []
for k in range(1, 13):
    j = (k+1)//2
    need = 16*np.sqrt(d)*(j**(1/s) if k % 2 else j**(-1/s))
    m = int(np.ceil(need**(1/(d/s-1))))+1
    lam = (j/m**d)**(1/s) if k % 2 else (j*m**d)**(-1/s)
    ok &= lam <= 1/(16*np.sqrt(d)*m)*(1+1e-12)
    l *= lam; mu /= float(m)**d; rows.append(mu/l**s)
print('  theta_k:', np.round(rows, 4), ' size conditions hold:', bool(ok))
print('  diameter of a grid cell / side for small m (claim "l_k <= diam P" fails when < 1):',
      {(d_, m_): round(np.sqrt(d_)*(1-1/m_-1/(16*np.sqrt(d_)*m_)), 3) for d_ in (1, 2, 3) for m_ in (2, 3, 10, 50)})

print('(5) supplement S1 (no dilation): sum_P (nu(P)/diam^s)^2 nu(P) <= (3/2) K mu(F) for nu = chi_F mu, K = packing constant; random cubes F')
d, s = 2, 1.3; worst = 0
for seed in range(4):
    rng = np.random.default_rng(seed); X, M, lab = build((3, 3, 3), d, s, rng, 0.7, 3.0); L = len(lab)-1
    cells = []                                                                 # (level, index set, diam)
    for k in range(L):
        for u in range(lab[k].max()+1):
            idx = np.where(lab[k] == u)[0]; cells.append((k, idx, diam(X[idx])))
    al = np.array([(M[i].sum()/dm**s)**2*M[i].sum() for _, i, dm in cells])
    first = np.array([i[0] for _, i, _ in cells]); K = 0
    for (k, i, dm) in cells:
        inside = np.array([kk >= k and lab[k][f] == lab[k][i[0]] for (kk, _, _), f in zip(cells, first)])
        K = max(K, al[inside].sum()/M[i].sum())
    for _ in range(400):
        q = X[rng.integers(len(X))]+rng.normal(size=d)*0.02; h = 10**rng.uniform(-3, 0)
        F = (np.abs(X-q) <= h/2).all(1)
        if not F.any(): continue
        nu = M*F; lhs = sum((nu[i].sum()/dm**s)**2*nu[i].sum() for _, i, dm in cells)
        worst = max(worst, lhs/(1.5*K*nu.sum()))
print(f'  max of lhs/((3/2) K mu(F)) over 1600 random cubes: {worst:.3f}')
