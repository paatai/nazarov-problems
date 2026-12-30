# Curated by Paata Ivanisvili
# Own test of Lemmas 2.1-2.3, Proposition 3.1, Lemma 3.2, (3.7) for Leja sequences and for random separated points.
import numpy as np
rng = np.random.default_rng(11)
def setup(x, delta):
    n = len(x)-1; lam = np.log(10/delta); D = abs(x[:, None]-x[None, :]); np.fill_diagonal(D, 1); k = -np.log(D); np.fill_diagonal(k, 2*lam)
    pi = np.zeros((n+1, n+1)); c = np.zeros(n+1); ls = np.zeros(n+1); G = np.zeros((n+1, n+1))
    for s in range(n):
        S = np.arange(s+1, n+1); A = np.ones((len(S)+1,)*2); A[:-1, :-1] = k[np.ix_(S, S)]; A[-1, -1] = 0
        sol = np.linalg.solve(A, np.r_[k[s, S], 1]); pi[s, S] = sol[:-1]; c[s] = -sol[-1]
        ls[s] = k[s, s]+c[s]-pi[s, S] @ k[S, s]; G[s, :s] = k[s, :s]+c[s]-pi[s, S] @ k[np.ix_(S, np.arange(s))]
    P = np.eye(n+1)
    for l in range(n-1, -1, -1): P[l, l+1:] = pi[l, l+1:] @ P[l+1:, l+1:]
    return lam, k, pi, c, ls, G, P
def check(x, delta, M, q, leja=None):
    n = len(x)-1; lam, k, pi, c, ls, G, P = setup(x, delta); e = {}
    e['min pi'] = min(pi[s, s+1:].min() for s in range(n)); e['c range'] = (c[:n].min(), c[:n].max()/(2*lam)); e['lam_s/lam'] = (ls[:n].min()/lam, ls[:n].max()/lam)
    e['2.3a'] = max(abs(ls[t]*P[l, t]-G[t, l]) for t in range(n) for l in range(t)) if n > 1 else 0
    h = M[:, None]+q[None, :]+np.array([k[:t].sum(0) for t in range(n+1)]); b1 = b2 = i1 = i2 = 0; V = 0; in2 = -9e9; L42 = -9e9
    for j in range(n):
        p = P[j]; t = np.arange(j, n); d = np.log(abs(x[j]-x[n]))+2*lam; b1 = max(b1, abs(p[t] @ c[t]-d)); b2 = max(b2, abs((p[t]**2) @ ls[t]-2*d)); V = max(V, p[t].sum()/(2*np.sqrt(n-j)))
        w = np.array([pi[s] @ h[s] for s in range(n)]); i1 = max(i1, abs(h[n, j]-h[n, n]-(p[t]*(ls[t]-(n-t)*c[t]+h[t, t]-w[t])).sum()))
        nu = np.zeros((n+1, n+1)); nu[j, j] = 1
        for s in range(j, n): nu[s+1] = nu[s]+p[s]*(pi[s]-np.eye(n+1)[s])
        for _ in range(6):
            a, b = np.sort(rng.choice(np.arange(j, n+1), 2, replace=False)) if n > j else (j, n)
            r = nu[a] @ h[a]+sum(p[s]*(w[s]-h[s, s]) for s in range(a, b))+sum(p[s]*(ls[s]*P[l, s]-c[s]) for s in range(a, b) for l in range(a, s)); i2 = max(i2, abs(nu[b] @ h[a]-r))
            if leja is not None:
                H, ell = leja; lhs = sum(p[s]*ls[s]*P[l, s] for s in range(a, b) for l in range(a, s)); in2 = max(in2, lhs-(H+ell*p[a:b].sum()+sum((s-a)*p[s]*c[s] for s in range(a, b))))
    e['2.3b'] = (b1, b2); e['V/(2 sqrt)'] = V; e['3.1'] = (i1, i2)
    if leja is not None: e['(3.7) lhs-rhs'] = in2; e['Lemma 3.2: max h_t[i], i>=t, minus H'] = max(h[t, t:].max() for t in range(n+1))-leja[0]
    return e
def rand_sep(n, r):    # random points in a disc with |x_i-x_l| in [delta,1]
    pts = []
    while len(pts) <= n:
        z = .5*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        if rng.random() < .5 and pts: z = pts[rng.integers(len(pts))]+r*(1+rng.random())*np.exp(2j*np.pi*rng.random())
        if abs(z) <= .5 and all(abs(z-w) >= r for w in pts): pts.append(z)
    return np.array(pts)
def leja(K, n, tau):
    K = K/ (max(abs(a-b) for a in K[::max(1, len(K)//300)] for b in K)); x = [K[rng.integers(len(K))]]; lw = np.log(abs(K-x[0])+1e-300); Mt = [0.]
    for m in range(1, n+1):
        Mt.append(lw.max()); cand = np.flatnonzero(lw >= lw.max()+np.log(tau)); i = rng.choice(cand); x.append(K[i]); lw = lw+np.log(abs(K-K[i])+1e-300)
    return np.array(x), np.array(Mt)
if __name__ == '__main__':
    for n, r in ((1, .3), (2, .4), (12, .05), (30, .01), (40, 1e-3)):
        x = rand_sep(n, r); x = x/max(1, abs(x[:, None]-x).max()); D = abs(x[:, None]-x)+np.eye(len(x)); e = check(x, D.min(), rng.normal(size=n+1)*5, rng.normal(size=n+1)*3)
        print('random n=%d' % n, {a: np.round(b, 12) if np.ndim(b) else round(float(b), 12) for a, b in e.items()})
    t = np.linspace(0, 1, 4001)
    sets = {'segment': t+0j, 'circle': np.exp(2j*np.pi*t[:-1]), 'cantor^2': None, 'countable 1/m^2': np.r_[0, 1/np.arange(1, 400.)**2]+0j}
    c1 = np.array([0.]); 
    for _ in range(5): c1 = np.r_[c1/4, c1/4+.75]
    sets['cantor^2'] = (c1[:, None]+1j*c1).ravel()
    for name, K in sets.items():
        for tau in (1, .3):
            n = 60; x, Mt = leja(K.astype(complex), n, tau); D = abs(x[:, None]-x)+np.eye(n+1); dl = D.min(); lam = np.log(10/dl)
            kk = -np.log(D); np.fill_diagonal(kk, 2*lam); h = Mt[:, None]+np.array([kk[:s].sum(0) for s in range(n+1)]); H = max(h[s, :s].max() for s in range(1, n+1)); e = check(x, dl, Mt, np.zeros(n+1), (H, -np.log(tau)))
            print(name, 'tau', tau, 'delta %.2e H/lam %.2f' % (dl, H/lam), {a: tuple(np.round(b, 9)) if np.ndim(b) else round(float(b), 9) for a, b in e.items()})
