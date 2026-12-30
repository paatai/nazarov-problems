# Curated by Paata Ivanisvili
# alpha = 1 with u >= 0: M+(s) = (1/2) log max_{u>=0} <u,T^2 u>/<u,u>, T = P_s f P_s, computed exactly by enumeration of supports; second derivative by differences.
import numpy as np, sys, itertools, time
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=4, suppress=True, linewidth=170)
def mplus(L, w, V, f, s):
    PP = V @ np.diag(np.exp(-s*w)) @ V.T; T = PP @ np.diag(f) @ PP; A = T @ T; K = len(f); best = (-1, None)
    for r in range(1, K+1):
        for S in itertools.combinations(range(K), r):
            e, U = np.linalg.eigh(A[np.ix_(S, S)])
            for j in range(r-1, -1, -1):
                x = U[:, j]
                if (x >= -1e-13).all() or (x <= 1e-13).all():
                    if e[j] > best[0]: u = np.zeros(K); u[list(S)] = np.abs(x); best = (e[j], u)
                    break
    return .5*np.log(best[0]), best[1], np.abs(np.linalg.eigvalsh(T)).max()
if __name__ == '__main__':
    t0 = time.time(); c = {}; neg = {}; w0 = {}
    while time.time()-t0 < 150:
        K = int(rng.integers(3, 6)); A = np.exp(rng.normal(size=(K, K))*1.5)*(rng.random((K, K)) < .7); A = np.triu(A, 1); A = A+A.T; L = np.diag(A.sum(1))-A; w, V = np.linalg.eigh(L)
        if w[-1] < 1e-9 or w[1] < 1e-6*w[-1]: continue
        L = L/w[-1]; w, V = np.linalg.eigh(L); s = np.exp(rng.uniform(-2.5, 1.2)); f = rng.normal(size=K); m0, u0, nT = mplus(L, w, V, f, s)
        if m0 > np.log(nT)-1e-6: continue
        d = .02*s; m1, m2 = mplus(L, w, V, f, s-d)[0], mplus(L, w, V, f, s+d)[0]; D = (m1+m2-2*m0)/d**2; c[K] = c.get(K, 0)+1; neg[K] = neg.get(K, 0)+(D < -1e-6)
        if K not in w0 or D < w0[K][0]: w0[K] = (D, s, u0, f, L)
    for K in sorted(c): print(f'K={K}: cases with active positivity {c[K]}, negative second derivative {neg[K]}, min {w0[K][0]:+.5f} at s={w0[K][1]:.3f}, u={w0[K][2]}, f={w0[K][3]}\n L={w0[K][4].tolist()}', flush=True)
