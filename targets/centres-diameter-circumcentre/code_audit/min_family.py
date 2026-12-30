# Curated by Paata Ivanisvili
"""Lower bounds for h_{m,d} (floating point) from exactly admissible functions T(w) = min( sqrt(q_m(w)), min_k a_k.w(sorted decreasingly) ), 0 <= a_k increasing (then T is symmetric and concave by the rearrangement inequality).
Ascent of int T^(N+1)/int T^N in the a_k (L-BFGS, analytic gradient, several starts) on 2^14 Sobol points, final value on 2^20 other points."""
import sys, numpy as np
from scipy.stats import qmc
from scipy.optimize import minimize
def pts(m, k, seed): U = np.sort(qmc.Sobol(m, seed=seed).random(1<<k), axis=1); return -np.sort(-np.diff(np.c_[np.zeros(len(U)), U, np.ones(len(U))], axis=1), axis=1)
def fg(x, K, W, r, N):
    b = x.reshape(K, -1); a = np.cumsum(b*b, axis=1); L = W @ a.T; k = L.argmin(1); l = L[np.arange(len(W)), k]; T = np.minimum(l, r); P = T**(N-1); B = (P*T).sum(); A = (P*T*T).sum(); R = A/B
    g = np.where(l < r, ((N+1)*P*T-R*N*P)/B, 0.); G = np.zeros((K, W.shape[1]))
    for j in range(W.shape[1]): G[:, j] = np.bincount(k, g*W[:, j], minlength=K)
    return -R, -(np.cumsum(G[:, ::-1], axis=1)[:, ::-1]*2*b).ravel()
def value(x, K, m, N, seed=11, k=20):
    W = pts(m, k, seed); a = np.cumsum(x.reshape(K, -1)**2, axis=1); T = np.sqrt((1-(W*W).sum(1))/2)
    for i in a: T = np.minimum(T, W @ i)
    return N/(N+1)*(T**(N+1)).sum()/(T**N).sum()
def fam(m, eta, c, w):                                                                             # the family of family2.py at sorted points w
    D = np.sqrt(2+2/m); s2 = (w*w).sum(1); beta = 1-2*(eta/D)**2; T = np.sqrt(np.maximum(0, (1-s2)/2)); o = np.where(s2 > beta)[0]; x = w[o]; lo = x.min(1); hi = x.max(1)
    for _ in range(45): k = (lo+hi)/2; z = np.minimum(x, k[:, None]); ok = (z*z).sum(1) <= beta*z.sum(1)**2; lo = np.where(ok, k, lo); hi = np.where(ok, hi, k)
    T[o] = np.minimum(T[o], eta/D*np.minimum(x, lo[:, None]).sum(1)); return T
def best(m, d, K=40, starts=2):
    N = d-m; W = pts(m, 15, 5); r = np.sqrt((1-(W*W).sum(1))/2); D = np.sqrt(2+2/m); mn = W.min(1); top = (0, None); h0 = value(np.full((1, m+1), 9.).ravel(), 1, m, N, k=15)
    f = lambda p: (lambda T: -(T**(N+1)).sum()/(T**N).sum())(np.minimum(fam(m, min(max(p[0], .3), .97), 0, W), mn/max(abs(p[1]), 1e-3))); t = minimize(f, [(d+1)/d*D*h0, .05], method="Nelder-Mead", options=dict(maxfev=120)); eta, c = min(max(t.x[0], .3), .97), max(abs(t.x[1]), 1e-3)
    for s in range(starts):
        rng = np.random.default_rng(s); u = pts(m, 12, 20+s); u = u[((u*u).sum(1) > 1-2*(eta/D)**2) & (u.min(1) > .01)]; p = np.minimum(fam(m, eta, 0, u), 1)**N; u = u[rng.choice(len(u), K-1, p=p/p.sum())]; f0 = fam(m, eta, 0, u); G = np.zeros_like(u); e = 1e-5
        for j in range(1, m+1): v = u.copy(); v[:, j] += e; v[:, 0] -= e; G[:, j] = (fam(m, eta, 0, v)-f0)/e                       # supergradient, a_0 = 0 modulo constants
        a = G+(f0-(G*u).sum(1))[:, None]; a = np.vstack([a, np.r_[np.full(m, 1e-3), 1/c]]); a = np.maximum.accumulate(np.maximum(a, 1e-6), axis=1); x0 = np.sqrt(np.maximum(np.diff(np.c_[np.zeros(K), a], axis=1), 1e-7))
        t2 = minimize(fg, x0.ravel(), args=(K, W, r, N), jac=True, method="L-BFGS-B", options=dict(maxiter=800, maxfun=1200, ftol=1e-13, gtol=1e-10))
        if -t2.fun > top[0]: top = (-t2.fun, t2.x)
    return value(top[1], K, m, N, k=18), N/(N+1)*top[0], np.cumsum(top[1].reshape(K, -1)**2, axis=1), N/(N+1)*-t.fun
if __name__ == "__main__":
    for d, ms in ((4, (2,)), (5, (2,)), (6, (2, 3)), (7, (2, 3)), (8, (3, 4)), (9, (3, 4)), (10, (3, 4, 5)), (11, (4, 5)), (12, (4, 5)), (13, (5, 6))):
        out = []
        for m in ms: v = best(m, d); out.append("m=%d: %.5f (sample %.5f)"%(m, v[0], v[1]))
        print("d=%d: "%d+"; ".join(out)+";  floor((d-1)/2) = %d"%((d-1)//2), flush=True)
