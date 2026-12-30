# Curated by Paata Ivanisvili
# Own test of Lemma 5 (levels) with trees: all clusters (main, tree points, centre, two outer points), many states (lambda,S), hostile and random S; are the constants independent of M?  Levels fall by 2 per layer, as in the text.
import numpy as np
rng = np.random.default_rng(2)
def test(p, P0, M, G=2, eps=0.01):
    X = 1+P0/p; b = np.cos(1/np.sqrt(p)); th = np.pi*(np.arange(p)+.5)/p; t = 2*np.arccos(b*np.cos(th)); dr = np.sin(th)/(p*np.sin(t/2)); r = X**(np.arange(M)-M)
    c = (r[:, None]*np.exp(1j*t)).ravel(); lay = np.repeat(np.arange(M), p); d = (r[:, None]*dr).ravel(); s = eps*8.0**-G*d/10
    tau = np.array([sum(((k >> i) & 1)*8.0**-(i+1) for i in range(G)) for k in range(1, 2**G)])
    q = np.concatenate([(c[:, None]+d[:, None]*tau/10).ravel(), [0], [2.5, -3+1j]]); lq = np.concatenate([np.repeat(lay, len(tau)), [-1], [M, M]])
    def logs(z): 
        with np.errstate(divide='ignore'): return np.log(np.abs(1-z[:, None]/c[None, :]))
    Lc, Lq = logs(c), logs(q); L0 = Lc.copy(); np.fill_diagonal(L0, 0)
    beta = -2*lay+np.array([Lc[i, lay < lay[i]].sum() for i in range(len(c))]); g = np.log(P0)-0.5
    states = []
    for l in range(M):
        idx = np.flatnonzero(lay == l); Ss = [[], list(idx[:p//2]), list(np.delete(idx, p//2)), list(idx[::2]), list(np.delete(idx, 0))]
        S = []
        for k in range(p-1): u = L0[np.ix_(idx, S)].sum(1) if S else np.zeros(p); u[[i-idx[0] for i in S]] = -99; S.append(idx[np.argmax(u)]); (Ss.append(list(S)) if k in (1, p//4, p//2, p-2) else 0)
        Ss += [list(idx[rng.random(p) < .5]) for _ in range(3)]; states += [(l, np.array(S, int)) for S in Ss if len(S) < p]
    y, Piq, Pic = [], [], []
    for l, S in states: V = np.r_[np.flatnonzero(lay < l), S].astype(int); R = np.setdiff1d(np.flatnonzero(lay == l), S); y.append(-2*l-(L0[np.ix_(R, S)].sum(1).max() if len(S) else 0)); Piq.append(Lq[:, V].sum(1)); Pic.append(L0[:, V].sum(1))
    y = np.array(y); Piq = np.array(Piq); Pic = np.array(Pic); ls = np.array([a[0] for a in states]); betaq = g+(y[:, None]+Piq+np.abs(ls[:, None]-lq[None, :])).max(0)
    lowlater, lowvis, up, up2 = 9e9, 9e9, 0, 9e9
    for a, (l, S) in enumerate(states):
        vis = lay < l; vis[S] = True; U = beta-Pic[a]-y[a]+np.where(vis, np.log(np.abs(c)/(3*s)), 0); k = lay-l; lt = k > 0
        if lt.any(): lowlater = min(lowlater, (U[lt]-(g-2)*k[lt]).min())
        if vis.any(): lowvis = min(lowvis, (U[vis]-np.abs(k[vis])).min())
        Uq = betaq-Piq[a]-y[a]; kq = lq-l; up = max(up, (U/(1+np.abs(k))**2).max(), (Uq/(1+np.abs(kq))**2).max()); K = np.r_[k, kq]; W = np.r_[U, Uq]; m = K >= 8
        if m.any(): up2 = min(up2, (W[m]/K[m]**2).min())
    return g, lowlater, lowvis, up, up2
for p, P0 in ((16, 12), (32, 16)):
    for M in (4, 8, 16):
        g, a, v, u, w = test(p, P0, M); print(f'p={p} P0={P0} (g={g:.2f}) M={M}: min over later layers of Upsilon-(g-2)k = {a:.2f} (claim >= 0); visited main clusters: min Upsilon-|k| = {v:.2f}; max Upsilon/(1+|k|)^2 = {u:.2f}; min over k >= 8 of Upsilon/k^2 = {w:.2f}')
