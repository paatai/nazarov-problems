# Curated by Paata Ivanisvili
# n >= 2, k = (x_1-y_1)/|x-y|^{n+1}; w = sum 4^i (delta at +-2^{-i} e_1), sigma = sum 4^{(n+1)j} delta at 2^j e_2, i,j = 1..L.
import numpy as np
for n in (2, 3):
    for L in (2, 4, 8, 16):
        t = np.array([s*2.0**-i for i in range(1, L+1) for s in (1, -1)]); wt = np.array([4.0**i for i in range(1, L+1) for s in (1, -1)])
        y = 2.0**np.arange(1, L+1); st = 4.0**((n+1)*np.arange(1, L+1))
        k = t[:, None]/(t[:, None]**2+y[None]**2)**((n+1)/2)
        A = np.sqrt(wt)[:, None]*k*np.sqrt(st)[None]; norm = np.linalg.norm(A, 2)
        o = np.argsort(t); B = B1 = Bs = Bs1 = 0.
        for a in range(L):
            for b in range(a+1, L+1):
                f = np.zeros(L); f[a:b] = 1; B = max(B, np.sqrt(((k @ (st*f))**2*wt).sum()/st[a:b].sum()))
        for a in range(2*L):
            for b in range(a+1, 2*L+1):
                idx = o[a:b]; g = np.zeros(2*L); g[idx] = 1; Bs = max(Bs, np.sqrt(((k.T @ (wt*g))**2*st).sum()/wt[idx].sum()))
                G = np.c_[g, g*t]; Gm = G.T @ (wt[:, None]*G); X = k.T @ (wt[:, None]*G); M = X.T @ (st[:, None]*X)
                if b-a > 1:
                    e = np.linalg.eigvals(np.linalg.solve(Gm, M)).real.max(); Bs1 = max(Bs1, np.sqrt(e))
        print("n=%d L=%2d: norm %.3f (norm/L %.3f); tests on 1_R: T %.3f, T* %.3f (/sqrt L: %.3f, %.3f); T* on 1_R(alpha+beta x_1): %.3f" % (n, L, norm, norm/L, B, Bs, B/L**.5, Bs/L**.5, Bs1))
