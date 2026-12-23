# Curated by Paata Ivanisvili
# Tests of the steps of the proof of S2, of the Turan-type Lemma 3, and of S3 and Proposition 6.
import numpy as np, itertools
rng = np.random.default_rng(132)

def rand_f(n, d, D, terms, kind):
    ks = set()
    while len(ks) < terms:
        s = rng.integers(0, d+1); S = rng.choice(n, s, replace=False); k = np.zeros(n, int)
        for j in S: k[j] = rng.choice([x for x in range(-D, D+1) if x])
        ks.add(tuple(k))
    K = np.array(sorted(ks)); c = rng.normal(size=len(K))+1j*rng.normal(size=len(K))
    if kind == 'linear+tiny': c = np.where((K != 0).sum(1) >= 2, 1e-3*c, c)
    if kind == 'heavy': c = c*np.exp(2*rng.normal(size=len(K)))
    return K, c/np.linalg.norm(c)

def lemma_key(K, c, D, d, nz=40, ns=4000):
    """E_sigma |h(sigma,t*)|^2 against V(z), exactly through the ANOVA formula and by simulation."""
    n = K.shape[1]; M = 2*D+1; ts = 2*np.pi*np.arange(1, M+1)/(2*D+2)
    kap = np.array([x for x in range(-D, D+1) if x]); m = {0: 1.}
    for x in kap: m[x] = np.exp(1j*x*ts).mean()
    assert all(abs(m[x]+1/M) < 1e-12 for x in kap); mk = np.vectorize(lambda x: m[x], otypes=[complex])(K)
    # quadratic form alpha
    Aq = np.exp(1j*np.outer(ts, kap)); Aq = Aq-Aq.mean(0); alpha = np.linalg.eigvalsh(Aq.conj().T@Aq/M)[0]
    worst = np.inf
    for _ in range(nz):
        z = np.exp(2j*np.pi*rng.random(n)); zk = np.prod(z[None, :]**K, axis=1)
        V = 0; proj = 0
        for j in range(n):
            g = np.zeros(len(kap), complex)
            for i, x in enumerate(kap):
                I = K[:, j] == x
                if I.any():
                    mm = mk[I].copy(); mm[:, j] = 1; zz = zk[I]/z[j]**x
                    g[i] = np.sum(c[I]*zz*np.prod(mm, axis=1))
            V += np.sum(abs(g)**2); b = g*z[j]**kap; proj += np.mean(abs(Aq@b)**2)
        sig = rng.integers(0, M, size=(ns, n)); ph = ts[sig]
        h = np.exp(1j*ph@K.T)@(c*zk); second = np.mean(abs(h)**2)
        worst = min(worst, proj/(alpha*V)); assert second > 0.8*proj-1e-12, (second, proj)
    return alpha, worst

def smallball(K, c, eps, N=400000):
    n = K.shape[1]; out = np.zeros(len(eps)); tot = 0
    for _ in range(N//20000):
        th = rng.random((20000, n)); f = np.exp(2j*np.pi*th@K.T)@c; a = abs(f); tot += len(a)
        out += [(a <= e).sum() for e in eps]
    return out/tot

print('key inequality of Step 2(alpha), t*_i = 2 pi i/(2D+2): alpha (claim >= 1/M), min over z of projection/(alpha V) (claim >= 1)')
for d, D in ((1, 1), (2, 1), (2, 2), (3, 1)):
    for kind in ('plain', 'linear+tiny', 'heavy'):
        K, c = rand_f(7, d, D, 30 if d > 1 else 8, kind); print('  d=%d D=%d %-12s %.2e %.4f' % ((d, D, kind)+lemma_key(K, c, D, d)))

print('fourth moments: max of E||h||^4/(E||h||^2)^2 over random h of degree <= d on {1..M}^n, against (16M)^d')
for d, M, n in ((1, 3, 6), (2, 3, 6), (3, 3, 6), (2, 5, 4)):
    Y = np.array(list(itertools.product(range(M), repeat=n))); w = 0
    for rep in range(60):
        h = np.zeros((len(Y), 3), complex)
        for s in range(d+1):
            for S in itertools.combinations(range(n), s):
                if rng.random() < .5: continue
                idx = np.zeros(len(Y), int)
                for j in S: idx = idx*M+Y[:, j]
                T = (rng.normal(size=(M**s, 3))+1j*rng.normal(size=(M**s, 3)))*np.exp(3*rng.normal(size=(M**s, 1)))
                h += T[idx]
        x = (abs(h)**2).sum(1); w = max(w, np.mean(x**2)/np.mean(x)**2) if x.any() else w
    print('  d=%d M=%d: %.2f <= %d' % (d, M, w, (16*M)**d))

print('small ball: P(|f|<=eps) for eps = 2^-1..2^-9, normalized f')
eps = 2.**-np.arange(1, 10)
def poly(expr, n):
    ks = {}; 
    for co, k in expr: ks[k] = ks.get(k, 0)+co
    K = np.array(list(ks)); c = np.array(list(ks.values()), complex); return K, c/np.linalg.norm(c)
ex = {}
ex['(1+z1)(1+z2)'] = poly([(1, (a, b)) for a in (0, 1) for b in (0, 1)], 2)
ex['(1+z1)^2/z1 (1+z2)^2/z2'] = poly([((1, 2, 1)[a+1]*(1, 2, 1)[b+1], (a, b)) for a in (-1, 0, 1) for b in (-1, 0, 1)], 2)
n = 12; E = np.eye(n, dtype=int)
ex['(sum 2cos)^2 off-diagonal, n=12'] = poly([(1, tuple(s*E[i]+t*E[j])) for i in range(n) for j in range(i) for s in (1, -1) for t in (1, -1)], n)
ex['sum z_i + 1e-3 sum z_i zbar_j'] = poly([(1, tuple(E[i])) for i in range(n)]+[(1e-3, tuple(E[i]-E[j])) for i in range(n) for j in range(n) if i != j], n)
ex['random d=3 D=1'] = rand_f(10, 3, 1, 60, 'plain'); KK, cc = rand_f(10, 2, 2, 60, 'heavy'); cc = np.where((KK != 0).any(1), cc, 0); ex['random d=2 D=2 heavy, mean 0'] = (KK, cc/np.linalg.norm(cc))
for name, (K, c) in ex.items():
    p = smallball(K, c, eps); I = np.flatnonzero(p > 5e-4); sl = np.log(p[I[0]]/p[I[-1]])/np.log(eps[I[0]]/eps[I[-1]])
    print('  %-34s' % name, ' '.join('%.4f' % x for x in p), ' slope %.2f' % sl)

print('Lemma 3: max over sparse p of int |p|^(-1/(2(n-1))) * ||p||_W^(1/(2(n-1))) (claim <= 5)')
x = (np.arange(400000)+rng.random(400000))/400000
for n in (2, 3, 5, 9, 17):
    w = 0
    for rep in range(60):
        kind = rep % 3
        if kind == 0: m = np.sort(rng.choice(2000, n, replace=False)); co = rng.normal(size=n)+1j*rng.normal(size=n)
        elif kind == 1: m = np.arange(n); co = np.array([float(__import__('math').comb(n-1, i)) for i in range(n)])*np.exp(2j*np.pi*rng.random()*np.arange(n))
        else: m = np.cumsum(rng.integers(1, 4, n)); co = np.exp(3*rng.normal(size=n)+2j*np.pi*rng.random(n))
        p = np.zeros(len(x), complex)
        for a, b in zip(m, co): p += b*np.exp(2j*np.pi*((a*x) % 1))
        g = 1/(2*(n-1)); w = max(w, np.mean((abs(p)/abs(co).sum())**-g))
    print('  n=%d: %.3f' % (n, w))

print('S3: mu(|f|<=eps) for f(x)=F(N_1 x,...,N_n x), N_j=Q^(j-1), against independent phases')
for Q in (4, 10, 100):
    n = 7 if Q > 10 else 10
    for d, D, kind in ((2, 1, 'plain'), (2, 1, 'linear+tiny')):
        K, c = rand_f(n, d, D, 40, kind); N = np.array([Q**j for j in range(n)], dtype=object)
        e = 2.**-np.arange(1, 7); q = smallball(K, c, e, 200000); cnt = np.zeros(len(e)); T = 200000
        # exact phases N_j x mod 1 through Q-adic digits
        dig = rng.integers(0, Q, size=(T, n+40 if Q < 100 else n+12)); wts = float(Q)**-np.arange(1, dig.shape[1]-n+2)
        ph = np.stack([dig[:, j:j+len(wts)]@wts for j in range(n)], axis=1)
        a = np.concatenate([abs(np.exp(2j*np.pi*ph[i:i+20000]@K.T)@c) for i in range(0, T, 20000)])
        print('  Q=%3d %-12s x:' % (Q, kind), ' '.join('%.4f' % np.mean(a <= t) for t in e), '| indep:', ' '.join('%.4f' % t for t in q))

print('Proposition 6 with J=2 frozen frequencies: N = (1, 3, 3 rho, 3 rho^2, ...), f(x) against F_x(theta)')
import random as pr
pr.seed(7)
for rho in (20, 1000):
    n = 6; J = 2; N = [1, 3]+[3*rho**i for i in range(1, n-1)]; K, c = rand_f(n, 2, 1, 40, 'plain'); T = 100000; q = 2**160
    X = [pr.randrange(q) for _ in range(T)]
    ph = np.array([[((x*Nj) % q)/q for Nj in N] for x in X])
    th = ph.copy(); th[:, J:] = rng.random((T, n-J))
    e = 2.**-np.arange(1, 7); a = abs(np.exp(2j*np.pi*ph@K.T)@c); b = abs(np.exp(2j*np.pi*th@K.T)@c)
    print('  rho=%4d f:' % rho, ' '.join('%.4f' % np.mean(a <= t) for t in e), '| F:', ' '.join('%.4f' % np.mean(b <= t) for t in e))
