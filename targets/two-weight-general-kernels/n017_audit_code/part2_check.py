# Curated by Paata Ivanisvili
# N017 audit, Part II, n = 1, k(x,y) = 1/(x-y), k(x,x) = 0: nested common point masses and "dust" that saturates (10.2).
# Checked: (10.3), (10.4), Lemma 9 (near field), (12.3), and |T|/(A_h+B+B*) of Theorem 3. K = 64, so M = 8.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); K = 64.0

def config(depth, width, dust):
    """tree of common atoms: children of t lie at distance d < l_t, with l_s = d^2/(64 l_t) * (at most); then dust of sigma or w."""
    pts = [(0.0, 1.0)]; level = [(0.0, 1.0)]
    for _ in range(depth):
        new = []
        for (t, l) in level:
            for _ in range(rng.integers(1, width+1)):
                d = l*rng.uniform(.2, .95)*rng.choice([-1, 1]); ls = d*d/(64*l)*rng.uniform(.3, 1)
                if all(abs(t+d-u) >= 8*np.sqrt(ls*m) for u, m in pts): new.append((t+d, ls)); pts.append((t+d, ls))
        level = new
    X, S, W = [], [], []
    for (t, l) in pts:
        a = np.exp(rng.normal()*.5); X.append(t); S.append(8*l*a); W.append(8*l/a)
    n0 = len(X)
    for _ in range(dust):
        t, l = pts[rng.integers(len(pts))]; y = t+l*rng.choice([-1, 1])*2.0**(-rng.uniform(0, 12))
        if min(abs(y-u) for u in X) < 1e-13: continue
        cs = min((y-X[i])**2/W[i] for i in range(n0)); cw = min((y-X[i])**2/S[i] for i in range(n0))
        c = rng.uniform(.02, .5)
        if rng.random() < .5: X.append(y); S.append(cs*c); W.append(0.)
        else: X.append(y); S.append(0.); W.append(cw*c)
    o = np.argsort(X); return np.array(X)[o], np.array(S)[o], np.array(W)[o]

def A2h(X, S, W):
    n = len(X); best = 0
    for i in range(n):
        for j in range(i, n):
            c, l = (X[i]+X[j])/2, X[j]-X[i]; out = np.r_[0:i, j+1:n]; d = (l+np.abs(X[out]-c))**2
            best = max(best, W[i:j+1].sum()*(S[out]/d).sum()+S[i:j+1].sum()*(W[out]/d).sum())
    return np.sqrt(best)

def tests(M, m, X):
    """sup |T(1_I p)|/|1_I p| over intervals and affine p; M in orthonormal coordinates, m = square roots of the masses."""
    k = np.where(m > 0)[0]; best = 0
    for a in range(len(k)):
        for b in range(a, len(k)):
            I = k[a:b+1]; x = X[I]-X[I[0]]; x = x/x[-1] if b > a else x
            Q = np.stack([m[I], m[I]*x], 1)/max(m[I].max(), 1e-300)
            u, s, _ = np.linalg.svd(Q, full_matrices=False); best = max(best, np.linalg.norm(M[:, I] @ u[:, s > 1e-10*s[0]], 2))
    return best

worst = dict(sep=np.inf, r104=0, lem9=0, r123=0, thm3=0, depth_N=0)
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 40):
    X, S, W = config(int(rng.integers(1, 4)), 2, int(rng.integers(3, 22))); n = len(X); A = A2h(X, S, W)
    h = np.sqrt(S*W/(K*A*A)); D = np.where(h > 0)[0]
    for i in D:
        for j in D:
            if i < j: worst['sep'] = min(worst['sep'], abs(X[i]-X[j])/np.sqrt(h[i]*h[j]))
    for i in range(n):
        for j in range(i, n):
            for l in {max(X[j]-X[i], 1e-300), *[v for v in h[i:j+1]*1.0001 if v > X[j]-X[i]]}:
                worst['r104'] = max(worst['r104'], S[i:j+1].sum()*W[i:j+1][h[i:j+1] < l].sum()/(A*A*l*l))
    dif = X[:, None]-X[None]; np.fill_diagonal(dif, 1); ker = 1/dif; np.fill_diagonal(ker, 0)
    M = np.sqrt(W)[:, None]*ker*np.sqrt(S)[None]
    near = np.abs(dif) < h[:, None]; np.fill_diagonal(near, False)
    worst['lem9'] = max(worst['lem9'], np.linalg.norm(np.abs(M)*near, 2)/A)
    cnt = near[D].sum(0).max() if len(D) else 0; worst['depth_N'] = max(worst['depth_N'], int(cnt))
    N = np.linalg.norm(M, 2); worst['thm3'] = max(worst['thm3'], N/(A+tests(M, np.sqrt(S), X)+tests(M.T, np.sqrt(W), X)))
    L = 64.0
    for _ in range(4):                                                          # (12.3) on random dyadic grids
        om = rng.uniform(0, 8)
        for lev in range(0, 46):
            lP = L*2.0**-lev; idx = np.floor((X-om+32)/lP)
            for q in np.unique(idx):
                s = S[idx == q].sum(); tot = 0
                for up in range(lev, -1, -1):
                    lA = L*2.0**-up; inA = np.floor((X-om+32)/lA) == np.floor(q*lP/lA); tot += (lP/lA)**2*W[inA & (h < lA)].sum()
                worst['r123'] = max(worst['r123'], s*tot/(A*A*lP*lP))
print({k: round(float(v), 3) for k, v in worst.items()})
print('required: sep >= 8; r104, r123 bounded by a constant (about K); lem9 <= 2; depth_N = largest number of overlapping near fields')
