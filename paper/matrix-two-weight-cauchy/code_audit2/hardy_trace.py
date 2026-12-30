# Curated by Paata Ivanisvili
# Discrete Hardy inequality with matrix weights: norm^2 of h -> (w_k^{1/2} x_k), x_k = sum_{i>=k} Z_i^{1/2} h_i,
# normalized by max_k tr(V_k W_k) (bound 4d) and by max_k ||W_k^{1/2} V_k^{1/2}||^2 (bound 4d^2).
import numpy as np
rng = np.random.default_rng(11)
def psd(G): return G @ G.conj().T
def sq(A):
    e, U = np.linalg.eigh(A); return U @ np.diag(np.sqrt(np.maximum(e, 0))) @ U.conj().T
def ratios(w, Z):
    n = len(w); d = w[0].shape[0]
    W = np.cumsum(w, axis=0); V = np.cumsum(Z[::-1], axis=0)[::-1]
    tr = max(np.trace(W[k] @ V[k]).real for k in range(n)); nm = max(np.linalg.norm(sq(W[k]) @ sq(V[k]), 2)**2 for k in range(n))
    sw = [sq(a) for a in w]; sz = [sq(a) for a in Z]
    H = np.zeros((n*d, n*d), complex)
    for k in range(n):
        for i in range(k, n): H[k*d:(k+1)*d, i*d:(i+1)*d] = sw[k] @ sz[i]
    N = np.linalg.norm(H, 2)**2
    return N/tr, N/nm
for d in (1, 2, 3, 4):
    bt = bn = 0
    for trial in range(250):
        n = int(rng.integers(2, 9)); rk = int(rng.integers(1, d+1)); a = rng.uniform(0, 2)
        G = [np.exp(a*(k-n/2)*rng.choice([.5, 1]))*(rng.normal(size=(d, rk))+1j*rng.normal(size=(d, rk))) for k in range(n)]
        F = [np.exp(-a*(k-n/2)*rng.choice([.5, 1]))*(rng.normal(size=(d, rk))+1j*rng.normal(size=(d, rk))) for k in range(n)]
        cur = None; step = .3
        for it in range(60):
            G2 = [g*np.exp(step*rng.normal())+step*np.linalg.norm(g)*rng.normal(size=g.shape)/2 for g in G] if it else G
            F2 = [g*np.exp(step*rng.normal())+step*np.linalg.norm(g)*rng.normal(size=g.shape)/2 for g in F] if it else F
            r = ratios(np.array([psd(g) for g in G2]), np.array([psd(g) for g in F2]))
            bt = max(bt, r[0]); bn = max(bn, r[1])
            if cur is None or r[1] > cur: cur, G, F = r[1], G2, F2
            else: step *= .97
    print("d", d, "| trace form: %.3f <= %d | norm form: %.3f <= %d" % (bt, 4*d, bn, 4*d*d), flush=True)
