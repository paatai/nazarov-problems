# Curated by Paata Ivanisvili
# Numerical sanity check (not a proof) of Section 9 (Theorem D2) of constructor_A.md: the matrix a_ij = eps_i eta_j h_tau(|x_i-y_j|)/q
# with x_i = 2+i/q, y_j = j/q (norm 1 for h = 1). Test ratios sup ||a(p 1_J)||/||p 1_J|| over ALL intervals J of indices and all
# polynomials p of degree <= d, for several truncations tau = (a,b), including those that cut through the support {1 <= |x-y| <= 3}.
import numpy as np
rng = np.random.default_rng(1)
def smooth(t):                                  # C^infinity step: 0 for t <= 0, 1 for t >= 1
    t = np.clip(t, 0, 1); f = lambda s: np.where(s > 0, np.exp(-1/np.maximum(s, 1e-300)), 0.0)
    return f(t)/(f(t)+f(1-t))
chi = lambda r: smooth(r-1)
def ratio(q, d, tau, eta):
    i = np.arange(1, q+1); x = 2+i/q; y = i/q; r = x[:, None]-y[None, :]
    H = chi(r/tau[0])*chi(tau[1]/r)
    K = H*eta[None, :]/q                        # eps_i does not change norms
    P = np.vander(2*y-1, d+1, increasing=True)  # p = sum c_k (2y-1)^k
    best = 0.0
    KP = K[:, :, None]*P[None, :, :]            # i, j, k
    C = np.concatenate([np.zeros((q, 1, d+1)), np.cumsum(KP, 1)], 1)
    M = np.concatenate([np.zeros((1, d+1, d+1)), np.cumsum(P[:, :, None]*P[:, None, :], 0)])
    for a in range(q):
        b = np.arange(a+d+1, q+1)
        if len(b) == 0: continue
        V = C[:, b]-C[:, [a]]                   # i, b, k
        G = np.einsum('ibk,ibl->bkl', V, V); N = M[b]-M[a]
        L = np.linalg.cholesky(N+1e-13*np.trace(N, axis1=1, axis2=2)[:, None, None]*np.eye(d+1))
        W = np.linalg.solve(L, G); W = np.linalg.solve(L, np.swapaxes(W, 1, 2))
        best = max(best, np.linalg.eigvalsh((W+np.swapaxes(W, 1, 2))/2)[:, -1].max())
    return np.sqrt(best)
for d in (0, 1, 2):
    for q in (25, 50, 100, 200):
        eta = min((rng.choice([-1., 1.], q) for _ in range(5)), key=lambda e: ratio(q, d, (.2, 9.), e))
        v = [ratio(q, d, t, eta) for t in ((.2, 9.), (.7, 9.), (1., 9.), (1.3, 9.), (.2, 5.), (.2, 3.), (1., 4.))]
        print('d=%d q=%3d  test ratios for 7 truncations:' % (d, q), np.round(v, 3), ' max*q^(1/3)/sqrt(log q) = %.2f' % (max(v)*q**(1/3)/np.sqrt(np.log(q))))
