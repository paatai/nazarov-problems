# Sanity check of Statement 1 (not used in the proof): n = 2, p = 2, s = 2, atomic measures with few atoms, kernel k(x,y) = (cos 3t, sin 3t)/|x-y|^2, t = arg(x-y)
# (non-degenerate, the direction turns). Hill climbing for a large quotient A/(T+T^t). T, T^t are computed for the closed squares whose edges pass through atoms
# and without truncation (a -> 0), so T, T^t are lower bounds and the quotient is an upper bound for the quotient of Statement 1 for these measures.
# Usage: python3 search_ratio.py SEED
import numpy as np, sys, itertools
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def K(d):  # d = x - y, shape (...,2)
    r2 = (d**2).sum(-1); t = np.arctan2(d[..., 1], d[..., 0]); m = r2 > 0
    out = np.zeros(d.shape); out[m] = (np.stack([np.cos(3*t), np.sin(3*t)], -1)[m])/r2[m][:, None]; return out
def ratio(X, Y, wx, sy):
    P = np.vstack([X, Y]); nx = len(X); xs = np.unique(P[:, 0]); ys = np.unique(P[:, 1])
    L = np.unique(np.round(np.concatenate([np.abs(xs[:, None]-xs[None]).ravel(), np.abs(ys[:, None]-ys[None]).ravel()]), 12)); L = L[L > 0]
    corners = [(a, b) for a in xs for b in ys]
    sq = []
    for (a, b) in corners:
        for l in L:
            for (sa, sb) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                sq.append((a if sa > 0 else a-l, b if sb > 0 else b-l, l))
    sq = np.unique(np.round(np.array(sq), 10), axis=0); e = 1e-9
    inside = (P[None, :, 0] >= sq[:, None, 0]-e) & (P[None, :, 0] <= sq[:, None, 0]+sq[:, None, 2]+e) & (P[None, :, 1] >= sq[:, None, 1]-e) & (P[None, :, 1] <= sq[:, None, 1]+sq[:, None, 2]+e)
    inside, idx = np.unique(inside, axis=0, return_index=True); sq = sq[idx]
    ix, iy = inside[:, :nx], inside[:, nx:]
    KM = K(X[:, None]-Y[None])  # nx x ny x 2
    Tout = np.einsum('qj,ijc,j->qic', iy, KM, sy)          # T 1_R at x_i, R = square q
    Tt = np.einsum('qi,ijc,i->qjc', ix, KM, wx)            # T^t 1_R at y_j
    sR, wR = iy@sy, ix@wx
    tT = np.where(sR > 0, ((Tout**2).sum(-1)*ix)@wx/np.maximum(sR, 1e-300), 0).max()
    tt = np.where(wR > 0, ((Tt**2).sum(-1)*iy)@sy/np.maximum(wR, 1e-300), 0).max()
    c = sq[:, :2]+sq[:, 2:]/2
    dx = np.sqrt(((X[None]-c[:, None])**2).sum(-1)); dy = np.sqrt(((Y[None]-c[:, None])**2).sum(-1))
    A1 = (sR*((~ix)*wx/(sq[:, 2:]+dx)**4).sum(-1)).max(); A2 = (wR*((~iy)*sy/(sq[:, 2:]+dy)**4).sum(-1)).max()
    return (np.sqrt(A1)+np.sqrt(A2))/(np.sqrt(tT)+np.sqrt(tt)+1e-300)
best = 0
for start in range(6):
    nx, ny = 6, 6; X, Y = rng.random((nx, 2)), rng.random((ny, 2)); lw, ls = rng.normal(0, 1.5, nx), rng.normal(0, 1.5, ny)
    cur = ratio(X, Y, np.exp(lw), np.exp(ls)); step = .3
    for it in range(1500):
        X2, Y2, lw2, ls2 = X.copy(), Y.copy(), lw.copy(), ls.copy()
        z = rng.integers(4)
        if z == 0: i = rng.integers(nx); X2[i] += step*rng.normal(size=2)*rng.random()
        elif z == 1: i = rng.integers(ny); Y2[i] += step*rng.normal(size=2)*rng.random()
        elif z == 2: i = rng.integers(nx); lw2[i] += 2*step*rng.normal()
        else: i = rng.integers(ny); ls2[i] += 2*step*rng.normal()
        r = ratio(X2, Y2, np.exp(lw2), np.exp(ls2))
        if r > cur: X, Y, lw, ls, cur = X2, Y2, lw2, ls2, r
        if it % 300 == 299: step *= .6
    best = max(best, cur); print(f'start {start}: quotient {cur:.3f}', flush=True)
print(f'seed {sys.argv[1] if len(sys.argv)>1 else 0}: best quotient {best:.3f}')
