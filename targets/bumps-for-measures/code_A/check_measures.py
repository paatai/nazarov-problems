# Curated by Paata Ivanisvili
# Numerical sanity checks (not a proof) for constructor_A.md, target bumps-for-measures.  psi(t) = (1+|log t|)^{1.3}, A(t) = t^2/log(e+t)^{1.3}.
# Part 1: dyadic model on [0,1): measures with singular part (cascade), absolutely continuous part, or both; D is normalised to 1;
#         reported: norm of the sparse form of Prop. 4.4, and the Carleson constants of Lemma 4.2.
# Part 2: the Hilbert transform (n = 1) between purely atomic measures, D taken over all intervals, normalised to 1: norm of the matrix.
#         A random search tries to make the norm large; the number of atoms grows.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
psi = lambda t: (1+np.abs(np.log(t)))**1.3
Afun = lambda t: t*t/np.log(np.e+t)**1.3
L = 9; N = 2**L

def lev(m):
    o = [None]*(L+1); o[L] = m
    for k in range(L-1, -1, -1): o[k] = o[k+1].reshape(-1, 2).mean(1)
    return o
def cascade(s):
    m = np.ones(1)
    for _ in range(L):
        a = rng.beta(s, s, size=m.size); m = np.stack([2*m*a, 2*m*(1-a)], 1).ravel()
    return np.maximum(m, 1e-14)
def lux(g):                                             # ||g||_{A,Q} for all dyadic Q (bisection)
    lo = [np.full(2**k, 1e-9) for k in range(L+1)]; hi = [np.full(2**k, g.max()*50+1) for k in range(L+1)]
    for k in range(L+1):
        G = g.reshape(2**k, -1)
        for _ in range(60):
            mid = np.sqrt(lo[k]*hi[k]); ok = Afun(G/mid[:, None]).mean(1) <= 1
            hi[k] = np.where(ok, mid, hi[k]); lo[k] = np.where(ok, lo[k], mid)
    return hi
def sparse():
    S = []; st = [(0, 0)]
    while st:
        k, j = st.pop(); S.append((k, j)); d = int(rng.integers(1, 3))
        if k+d <= L:
            ch = np.arange(j*2**d, (j+1)*2**d); st += [(k+d, int(c)) for c in rng.choice(ch, size=len(ch)//2, replace=False)]
    return S
def functional(kind):                                   # returns averages <sigma>_Q and Lambda_Q on all levels
    sing = cascade(rng.choice([.1, .3, 1.])) if kind in ('sing', 'both') else np.zeros(N)
    s = cascade(rng.choice([.3, 1., 4.])) if kind in ('ac', 'both') else np.zeros(N)
    av = lev(sing+s); Lam = [psi(a) for a in av]
    if kind != 'sing':
        n2 = lux(np.sqrt(s)); Lam = [np.minimum(Lam[k], av[k]/n2[k]**2) for k in range(L+1)]
    return av, Lam

worst = {}; carl = {}; lowest = 9.
for km in ('sing', 'ac', 'both'):
    for kn in ('sing', 'ac', 'both'):
        for t in range(6):
            am, Lm = functional(km); an, Ln = functional(kn); lowest = min(lowest, min(x.min() for x in Lm), min(x.min() for x in Ln))
            D = max((am[k]*an[k]*Lm[k]*Ln[k]).max() for k in range(L+1)); S = sparse()
            M = np.zeros((N, N)); cm = np.zeros(N)
            mm, nn = np.sqrt(am[L]/N), np.sqrt(an[L]/N)
            for k, j in S:
                w = 2**(L-k); I = slice(j*w, (j+1)*w); M[I, I] += 2.0**k*np.outer(mm[I], nn[I])
            v = np.linalg.norm(M, 2)/np.sqrt(D); worst[km, kn] = max(worst.get((km, kn), 0), v)
            acc = np.zeros(N)
            for k in range(L, -1, -1):
                inS = np.zeros(2**k); 
                for kk, j in S:
                    if kk == k: inS[j] = 1
                acc += np.repeat(inS*am[k]/Lm[k], 2**(L-k)); carl[km] = max(carl.get(km, 0), (lev(acc)[k]/am[k]).max())
print('Part 1: norm of the sparse form / D^{1/2}:', {k: round(v, 2) for k, v in worst.items()})
print('        Carleson constants of sigma(Q)/Lambda_Q:', {k: round(v, 2) for k, v in carl.items()}, ' min Lambda:', round(lowest, 3))

def Dint(x, m, w):                                      # x sorted positions, m, w masses (one of them 0); minimal intervals only
    cm = np.concatenate([[0], np.cumsum(m)]); cw = np.concatenate([[0], np.cumsum(w)]); a, b = np.triu_indices(len(x), 1)
    l = x[b]-x[a]; p = (cm[b+1]-cm[a])/l; q = (cw[b+1]-cw[a])/l; ok = (p > 0) & (q > 0)
    return (p[ok]*psi(p[ok])*q[ok]*psi(q[ok])).max()
def ratio(x, z, side):
    o = np.argsort(x); x = x[o]; z = z[o]; side = side[o]; mass = np.exp(z); m = np.where(side, mass, 0); w = np.where(side, 0, mass)
    if np.diff(x).min() < 1e-12: return 0.
    # scale invariance is absent: (mu,nu) -> (c mu, nu); take the best normalisation by dividing nu by D
    y, X = x[side], x[~side]; K = 1/(X[:, None]-y[None, :]); nm = np.linalg.norm(np.sqrt(w[~side])[:, None]*K*np.sqrt(m[side])[None, :], 2)
    return nm/np.sqrt(Dint(x, m, w))
for n in (8, 16, 32, 64):
    best = 0
    for rs in range(4):
        x = np.sort(rng.random(2*n)) if rs % 2 else np.sort(np.concatenate([2.0**-rng.uniform(0, 12, n), rng.random(n)]))
        z = rng.normal(size=2*n)*2; side = np.zeros(2*n, bool); side[rng.permutation(2*n)[:n]] = True
        r = ratio(x, z, side); it = {8: 6000, 16: 5000, 32: 3000, 64: 1200}[n]
        for i in range(it):
            j = rng.integers(0, 2*n, size=max(1, int(rng.choice([1, 2, n//4])))); x2, z2 = x.copy(), z.copy()
            z2[j] += rng.normal(size=len(j))*rng.choice([.1, .5, 2]); x2[j] = np.clip(x2[j]+rng.normal(size=len(j))*10.0**rng.uniform(-6, -.5), 0, 1)
            r2 = ratio(x2, z2, side)
            if r2 > r: r, x, z = r2, x2, z2
        best = max(best, r)
    print('Part 2: %3d + %3d atoms: largest ||H|| / D^{1/2} found: %.3f' % (n, n, best))
