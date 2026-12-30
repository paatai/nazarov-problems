# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Theorem 1.2 (and the step N(F) <= N([b-|F|,b]) of [P], Theorem D), by linear programming.
# I = [0,1], real functions of H_Lambda, Lambda = union of lists Lambda(K_i,D_i,N_i) with centre 0 and D_i < Dmax.
# (1) sup_I|q| <= (49/60)^{1/2} (4/|E|)^{n-1} sup_E|q|;  (2) one-sided: F in (0,b], x in [0,min F].
import sys
sys.path.insert(0, '/tmp/pylib')
import numpy as np
from scipy.optimize import linprog

def basis(lams, x):
    """real basis of the symmetric list lams (centre 0, multiplicities <= 2 are allowed) at the points x (centred)"""
    cols = []
    L = np.sort(np.array(lams))
    used = {}
    for l in L:
        if l > 1e-12:
            k = used.get(round(l, 9), 0); used[round(l, 9)] = k + 1
            cols += [x**k*np.cos(l*x), x**k*np.sin(l*x)]
        elif abs(l) <= 1e-12:
            k = used.get(0.0, 0); used[0.0] = k + 1
            cols.append(x**k)
    return np.array(cols).T

def rand_list(rng, nmax, Dmax, kinds):
    while True:
        L = []
        for _ in range(int(rng.integers(1, 3)) if kinds > 1 else 1):
            D = rng.uniform(0.6, 1)*Dmax
            k = int(rng.integers(2, 4))
            h = k//2
            a = np.sort(rng.uniform(0.02, 0.48, size=h))
            K = np.concatenate([-a, [0.0]*(k % 2), a])*D
            N = int(rng.integers(1, 5))
            for j in range(N):
                L += list(K+D*(j-(N-1)/2))
        if 2 <= len(L) <= nmax:
            return np.array(L), D

def rand_set(rng, onesided):
    m = int(rng.integers(1, 5))
    c = np.sort(rng.uniform(0, 1, size=2*m))
    if onesided: c = c*0.9+0.1
    if rng.random() < 0.5:           # keep the last component at the right end
        c[-1] = 1.0
    return [(c[2*i], c[2*i+1]) for i in range(m) if c[2*i+1]-c[2*i] > 0.01]

def extmax(lams, E, lo, hi, m=9, rounds=5):
    """max over x in [lo,hi]: grid, then local refinement around the best grid point"""
    best = 0
    for r in range(rounds):
        xs = np.linspace(lo, hi, m)
        vals = [ext(lams, E, np.array([x])) for x in xs]
        if any(v is None for v in vals): return None
        j = int(np.argmax(vals)); best = max(best, vals[j])
        h = (hi-lo)/(m-1)
        lo, hi = max(lo, xs[j]-h), min(hi, xs[j]+h)
    return best

def ext(lams, E, xs, npt=260):
    """max over x in xs of sup{q(x): |q|<=1 on E} (grid on E: gives an upper bound up to the grid error)"""
    d = sum(b-a for a, b in E)
    pts = np.concatenate([(a+b)/2-(b-a)/2*np.cos(np.pi*np.arange(max(6, int(npt*(b-a)/d)+2))/(max(6, int(npt*(b-a)/d)+2)-1)) for a, b in E])
    g = np.linspace(0, 1, 500)
    A = basis(lams, np.concatenate([g, pts, xs])-0.5)
    Q, R = np.linalg.qr(A[:500])
    if np.min(np.abs(np.diag(R)))/np.max(np.abs(np.diag(R))) < 1e-9:
        return None
    Ri = np.linalg.inv(R)
    P = A[500:500+len(pts)] @ Ri; X = A[500+len(pts):] @ Ri
    best = 0
    G = np.vstack([P, -P]); h = np.ones(2*len(pts))
    for i in range(len(xs)):
        r = linprog(-X[i], A_ub=G, b_ub=h, bounds=[(None, None)]*A.shape[1], method='highs')
        if r.status == 0:
            best = max(best, -r.fun)
    return best

if __name__ == '__main__':
    seed, trials, nmax, Dmax, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    rng = np.random.default_rng(seed)
    worst = 0; worst2 = -9; cnt = 0
    for t in range(trials):
        lams, D = rand_list(rng, nmax, Dmax, 2)
        n = len(lams)
        E = rand_set(rng, mode == 'one')
        if not E: continue
        d = sum(b-a for a, b in E)
        if d < 0.12: continue
        if mode == 'two':
            v = ext(lams, E, np.linspace(0, 1, 21))
            if v is None: continue
            q = np.log(max(v, 1e-300))/((n-1)*np.log(4/d)+0.5*np.log(49/60))
            cnt += 1
            if q > worst:
                worst = q; print('n=%d D=%.3f |E|=%.3f sup=%.4g quotient of logs=%.4f  E=%s' % (n, D, d, v, q, [(round(a, 3), round(b, 3)) for a, b in E]), flush=True)
        else:
            a, b = E[0][0], E[-1][1]
            v = extmax(lams, E, 0.0, a)
            w = extmax(lams, [(b-d, b)], 0.0, b-d)
            if v is None or w is None or w == 0 or v == 0: continue
            cnt += 1
            r = np.log(v/w) if v > 1.0001 else -9
            if r > worst2:
                worst2 = r; print('n=%d D=%.3f |F|=%.3f N(F)=%.6g N(interval)=%.6g log quotient=%.2e' % (n, D, d, v, w, r), flush=True)
    print('done', mode, 'cases', cnt, 'largest', worst if mode == 'two' else worst2)
