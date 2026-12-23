"""Curated by Paata Ivanisvili
Tests of Theorems E and F of blind_statements_A.md on small cubes (evidence only).
E: ratio [E H N H + D_{2/p}(|H|)] / (d E H^2) for random f in T_d, also after a local minimisation: must be >= 1.
ED for products: D_s(R) / E R N R for random products R: must be <= (1-s)^2.
F: all sign patterns for which |f| = u (a product, or a product on each half cube: a tree of depth 1) and f in T_d, n = 3, 4:
   E|f|^{p-2} f N f / (d E|f|^p) compared with the constant 2(p-1)/(p^2-2p+2) times (1-3 delta/2) and times (1-delta)."""
import itertools, sys, numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(3)

def cube(n):
    X = np.array(list(itertools.product((1, -1), repeat=n))); S = np.array(list(itertools.product((0, 1), repeat=n)))
    W = np.array([[np.prod(x[s == 1]) for s in S] for x in X], float)            # W[x,S] = w_S(x)
    return X, S.sum(1), W

def energy(W, lev, h): c = W.T@h/len(h); return (lev*c*c).sum()                  # E h N h

def D(W, lev, R, s):
    n = lev.max(); N = len(R); tot = 0.; Rs = np.where(R > 0, np.abs(R)**s, 0.)
    for j in range(n):
        A = Rs[:, None]*W[:, lev <= j]; Q, sv, _ = np.linalg.svd(A, full_matrices=False); Q = Q[:, sv > 1e-11*sv.max()] if sv.max() > 0 else Q[:, :0]
        tot += max(0., (R@R-((Q.T@R)**2).sum())/N)
    return tot

def ratioE(W, lev, f, p, d):
    H = np.sign(f)*np.abs(f)**(p/2); return (energy(W, lev, H)+D(W, lev, np.abs(H), 2/p))/(d*(H@H)/len(H))

if __name__ == '__main__':
    print('Theorem E: smallest ratio (random / after minimisation)')
    for n in (2, 3, 4, 5):
        X, lev, W = cube(n)
        for d in range(1, n+1):
            idx = np.flatnonzero(lev >= d); out = []
            for p in (2.2, 3., 4., 10.):
                best = 9.; arg = None
                for _ in range(60):
                    c = rng.standard_normal(len(idx))*rng.choice([1, .05], len(idx)); r = ratioE(W, lev, W[:, idx]@c, p, d)
                    if r < best: best, arg = r, c
                m = best if n > 4 else min(best, minimize(lambda c: ratioE(W, lev, W[:, idx]@c, p, d), arg, method='Nelder-Mead', options=dict(maxfev=600)).fun)
                out.append('p=%g: %.4f/%.4f' % (p, best, m))
            print(f'  n={n} d={d}  '+'  '.join(out), flush=True)
    print('products: largest D_s(R)/(E R N R (1-s)^2), s = 2/p')
    for n in (1, 3, 5):
        X, lev, W = cube(n); w = 0.
        for _ in range(300):
            s = rng.uniform(.05, .95); u = np.exp(rng.normal(0, rng.choice([.1, 1, 3]), (n, 2))); u[rng.random((n, 2)) < .05] = 0
            R = np.prod([np.where(X[:, i] == 1, u[i, 0], u[i, 1]) for i in range(n)], axis=0)
            e = energy(W, lev, R)
            if e > 1e-9*(R@R): w = max(w, D(W, lev, R, s)/e/(1-s)**2)
        print(f'  n={n}: {w:.6f}')
    print('Theorem F: smallest E|f|^(p-2) f N f/(d E|f|^p) divided by the constant 2(p-1)/(p^2-2p+2)')
    vals = (1., 2., 3., .5, 0.)
    for n in (3, 4):
        X, lev, W = cube(n); M = 2**n; pat = 1-2*((np.arange(2**(M-1))[:, None] >> np.arange(M)) & 1).astype(np.int8)
        for depth in (0, 1):
            res = {}; raw = {}
            for _ in range(400 if n == 3 else 60):
                u = [np.prod([np.where(X[:, i] == 1, *rng.choice(vals[:4] if rng.random() < .8 else vals, 2)) for i in range(depth, n)], axis=0) for _ in range(2)]
                a = u[0] if depth == 0 else np.where(X[:, 0] == 1, u[0], u[1]*rng.choice((1., 2., .5)))
                if not a.any(): continue
                C = (pat*a)@W
                for d in range(1, n+1):
                    if depth and d == 1: continue
                    ok = (np.abs(C[:, lev < d]) < 1e-9).all(1)
                    for f in (pat[ok]*a)[:200]:
                        nf = W@(lev*(W.T@f))/M
                        for p in (2.5, 4., 9.):
                            v = (np.abs(f)**(p-2)*f*nf).sum()/(d*(np.abs(f)**p).sum())/(2*(p-1)/(p*p-2*p+2)); res[d] = min(res.get(d, (9., 0)), (v, res.get(d, (0, 0))[1])); res[d] = (res[d][0], res[d][1]+1); raw[d, p] = min(raw.get((d, p), 9.), v*(2*(p-1)/(p*p-2*p+2)))
            for d in sorted(res):
                print(f'  n={n} depth={depth} d={d}: smallest {res[d][0]:.4f}  (claimed factor {1-1.5*depth/d:.3f}, my factor {1-depth/d:.3f}; {res[d][1]} cases)')
                print('      smallest E|f|^(p-2) f N f/(d E|f|^p) for p = 2.5, 4, 9: '+', '.join('%.4f' % raw[d, p] for p in (2.5, 4., 9.)), flush=True)
