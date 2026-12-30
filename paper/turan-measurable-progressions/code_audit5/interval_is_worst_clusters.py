# Curated by Paata Ivanisvili
# Theorem 12.1: for symmetric clusters with D < 2 pi/|I|, I = [0,1], and b at the right end of I an interval is the worst set of measure delta
# (this is how [L3, Theorem 1.7] works), and sup_I|p| <= (49/60)^(1/2) (4/delta)^(n-1) sup_E|p|. Control: D > 2 pi/|I|, two resonant intervals.
import numpy as np
rng = np.random.default_rng(3)
def basis(lam, x):
    lam = sorted(lam); cols = []; prev = None; r = 0
    for l in lam:
        r = r+1 if prev is not None and abs(l-prev) < 1e-13 else 0
        cols.append((x-.5)**r*np.exp(1j*l*(x-.5))); prev = l
    return np.array(cols).T
def ratio(lam, E, b, M=240, it=250):
    x = np.concatenate([u+(v-u)*(1-np.cos(np.pi*np.linspace(0, 1, max(12, int(M*(v-u)/sum(q-p for p, q in E))))))/2 for u, v in E])
    Q, R = np.linalg.qr(basis(lam, x)); vb = np.linalg.solve(R.T, basis(lam, np.array([b]))[0]); w = np.full(len(x), 1/len(x)); lo = 0; hi = np.inf
    for _ in range(it):  # Lawson's iteration for min max |p| on E with p(b) = 1
        c = np.linalg.solve((Q.conj().T*w) @ Q, vb.conj()); c /= vb @ c; v = np.abs(Q @ c); lo = max(lo, np.sqrt((w*v*v).sum())); hi = min(hi, v.max()); w = w*v; w /= w.sum()
        if hi/lo < 1.0005: break
    return 1/hi, 1/lo
def rs(m, d):
    a = rng.dirichlet(np.ones(m))*d; g = rng.dirichlet(np.ones(m+1))*(1-d); p = 0; E = []
    for i in range(m): p += g[i]; E.append((p, p+a[i])); p += a[i]
    return E
fam = {'one progression, N=3 (test of the program)': (lambda D, k: [-D, 0, D]), 'pairs, N=2': (lambda D, k: [s*k*D+j*D for s in (1, -1) for j in (-.5, .5)]), 'pairs, N=3': (lambda D, k: [s*k*D+j*D for s in (1, -1) for j in (-1, 0, 1)]),
       'K={-k,0,k}, N=2': (lambda D, k: [s*k*D+j*D for s in (1, 0, -1) for j in (-.5, .5)]), 'pairs N=2 and {0} N=2 with half the step': (lambda D, k: [s*k*D+j*D for s in (1, -1) for j in (-.5, .5)]+[-D/4, D/4])}
for name, L in fam.items():
    out = []
    for lo, hi in ((.55, .999), (1.1, 2.0)):
        m = 0; base = 0
        for t in range(34):
            f = rng.uniform(lo, hi); D = 2*np.pi*f; lam = L(D, rng.uniform(.03, .47)); n = len(lam); d = rng.uniform(.08, .4); g = min(1/f, .98-d/2); s = rng.uniform(0, 1-d/2-g)
            E = rs(int(rng.integers(2, 4)), d) if t % 2 else [(s, s+d/2), (s+g, min(1., s+g+d/2))]
            r = ratio(lam, E, 1.0); wi = max(ratio(lam, [(u, u+d)], 1.0)[1] for u in np.linspace(0, 1-d, 13)); m = max(m, r[0]/wi); base = max(base, r[1]/((49/60)**.5*(4/d)**(n-1)))
        out.append((m, base))
    print('%-42s D|I| < 2pi: against the worst interval %.4f, against the bound %.4f | control D|I| > 2pi: %.4f' % (name, *out[0], out[1][0]))
