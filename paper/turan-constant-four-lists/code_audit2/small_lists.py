# Curated by Paata Ivanisvili
# sup |p(b)| over p in H_Lambda with |p| <= 1 on E (I = [0,1]) by Lawson's iteration; upper and lower values are printed.
# Test 1: Theorem 1.7, sup_I|p| <= c_n(r) sup_E|p|, for symmetric lists. Test 2: the constant 4 for small lists of the other theorems.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
def basis(lam, x):
    lam = sorted(lam); cols = []; prev = None; r = 0
    for l in lam:
        r = r+1 if prev is not None and abs(l-prev) < 1e-13 else 0
        cols.append((x-.5)**r*np.exp(1j*l*(x-.5))); prev = l
    return np.array(cols).T
def ratio(lam, E, b, M=500, it=400):
    x = np.concatenate([u+(v-u)*(1-np.cos(np.pi*np.linspace(0, 1, max(12, int(M*(v-u)/sum(q-p for p, q in E))))))/2 for u, v in E])
    B = basis(lam, x); Q, R = np.linalg.qr(B); vb = np.linalg.solve(R.T, basis(lam, np.array([b]))[0])
    w = np.full(len(x), 1/len(x)); lo = 0; hi = np.inf  # minimize max |Q c| with vb.c = 1
    for _ in range(it):
        G = (Q.conj().T*w) @ Q; c = np.linalg.solve(G, vb.conj()); c /= vb @ c
        v = np.abs(Q @ c); l2 = np.sqrt((w*v*v).sum()); lo = max(lo, l2); hi = min(hi, v.max())
        w = w*v; w /= w.sum()
        if hi/lo < 1.0005: break
    return 1/hi, 1/lo   # lower and upper value of the supremum of |p(b)| (on the grid of E)
def cn(n, r):
    y = 2*r-1; P = [1.0, y]
    for k in range(1, n): P.append(((2*k+1)*y*P[k]-k*P[k-1])/(k+1))
    return np.sqrt(sum((2*k+1)*P[k]**2 for k in range(n)))
def sets(m, delta):  # m intervals of total length delta in [0,1]
    a = rng.dirichlet(np.ones(m))*delta; g = rng.dirichlet(np.ones(m+1))*(1-delta)
    if rng.random() < .4: g = g*(rng.random(m+1) < .6)+1e-9; g *= (1-delta)/g.sum()
    p = 0; E = []
    for i in range(m): p += g[i]; E.append((p, p+a[i])); p += a[i]
    return E
def supI(lam, E):
    best = (0, 0, 0); bs = sorted(set([0., 1.]+[(E[i][1]+E[i+1][0])/2 for i in range(len(E)-1)]+list(np.linspace(.04, .96, 13))))
    for b in bs:
        if any(u <= b <= v for u, v in E): continue
        l, h = ratio(lam, E, b); best = max(best, (l, h, b))
    return best
T = int(sys.argv[2]) if len(sys.argv) > 2 else 60
sym = {'(-a,-a,a,a), a<pi': lambda f: [-np.pi*f]*2+[np.pi*f]*2, '(-a,0,0,a)+..., n=5': lambda f: [-2*np.pi*f, 0, 2*np.pi*f, -np.pi*f, np.pi*f],
       '(-a)^3,(a)^3': lambda f: [-np.pi*f]*3+[np.pi*f]*3, '3-term, each twice': lambda f: [-2*np.pi*f, 0, 2*np.pi*f]*2, '4-term progression': lambda f: [-3*np.pi*f, -np.pi*f, np.pi*f, 3*np.pi*f]}
print('Test 1. quotient sup_I/(c_n(r) sup_E): inside the hypothesis (f < 1) and outside (f > 1)')
for name, L in sym.items():
    res = {}
    for inside in (True, False):
        m = 0; arg = None
        for t in range(T):
            f = rng.choice([rng.uniform(.05, 1), rng.uniform(.9, .9999)]) if inside else rng.uniform(1.02, 1.6)
            d = rng.uniform(.08, .7); E = sets(int(rng.integers(1, 4)), d); lam = L(f); l, h, b = supI(lam, E); q = l/cn(len(lam), 1/d)
            if q > m: m, arg = q, (round(f, 3), round(d, 3), round(b, 3))
        res[inside] = (m, arg)
    print('  %-22s inside: %.4f %s   outside: %.4f %s' % (name, *res[True], *res[False]))
print('Test 2. (quotient)^(1/(n-1)) * |E|/|I| for small lists, to compare with 4')
fam = {'k=2, n=8, any spread': lambda: [0]*int(rng.integers(1, 8))+[10**rng.uniform(-.5, 1.7)]*8, 'k=3, n=9': lambda: sorted(rng.uniform(0, 30, 3)[rng.integers(0, 3, 9)]),
       'two blocks, h|I| in (0,9)': lambda: list(rng.uniform(.1, 9)*np.array([0, 1, 2, 3]+[int(rng.integers(5, 12))+j for j in range(4)]))}
for name, F in fam.items():
    m = 0
    for t in range(T):
        lam = list(F()); lam = lam[:8] if 'k=2' in name else lam; d = rng.uniform(.05, .6); E = sets(int(rng.integers(1, 4)), d); l, h, b = supI(lam, E); v = l**(1/(len(lam)-1))*d
        if v > m: m, arg = v, (len(lam), round(d, 3), len(E), round(b, 3))
    print('  %-28s largest base %.4f (n, |E|, number of intervals, b) = %s' % (name, m, arg))
