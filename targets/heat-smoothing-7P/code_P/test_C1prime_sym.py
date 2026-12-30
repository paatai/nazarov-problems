# Curated by Paata Ivanisvili
# (C1') for symmetric functions on {-1,1}^m: maximise log[ ||P_r(U^a f)||_2 / (r^d ||f||_p ||u||_2^a) ], U = P_r u, u >= 0, f in T_d symmetric.
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln
def kraw(m):
    b = np.sqrt((np.arange(1, m+1))*(m-np.arange(m))*1.0); J = np.diag(b, 1)+np.diag(b, -1); lam, Q = np.linalg.eigh(J); Q = Q[:, np.argsort(-lam)]; Q = Q*np.sign(Q[0]); return Q.T
def run(m, d, p, r, starts=8, seed=0):
    j = np.arange(m+1); lw = gammaln(m+1)-gammaln(j+1)-gammaln(m-j+1)-m*np.log(2); Psi = kraw(m); a = 1-2/p; PP = Psi @ np.diag(r**np.arange(m+1.)) @ Psi.T; PP = np.maximum(PP, 0)     # acts on h sqrt(w), h -> P_r h; positive kernel
    sq = np.exp(lw/2); fa = np.exp(lw*(1/p-.5)); A = Psi[:, d:]*fa[:, None]; q, _ = np.linalg.qr(A/np.linalg.norm(A, axis=0)); A = q; nb = A.shape[1]          # f w^{1/p} = A c
    # U^a f in L^2: (U sqrt w)^a * (f w^{1/p}) * w^{1/2-a/2-1/p} = (U sqrt w)^a (f w^{1/p})   (exponents add up)
    rng = np.random.default_rng(seed); best = (-9e9, None, None)
    def fun(z):
        g = A @ z[:nb]; y = z[nb:]-z[nb:].max(); u = np.exp(y); U = PP @ u+1e-300; W = U**a; G = PP @ (W*g); ag = np.abs(g); nf = (ag**p).sum(); nu = (u*u).sum(); ng = (G*G).sum()
        val = .5*np.log(ng)-np.log(nf)/p-a/2*np.log(nu)-d*np.log(r); h = PP @ (G/ng); gg = W*h-ag**(p-2)*g/nf; gu = (PP @ (a*W/U*g*h)-a*u/nu)*u
        i = z[nb:].argmax(); gy = gu.copy(); gy[i] -= gu.sum()
        return -val, -np.concatenate([A.T @ gg, gy])
    for t in range(starts):
        x0 = rng.uniform(0, m/2); wd = rng.uniform(1, 2+m/6); bump = -((j-x0)/wd)**2
        if t % 2 == 0: g0 = np.exp(bump)*np.cos(rng.uniform(0, 3)*j+rng.uniform(0, 6)); c0 = A.T @ g0
        else: c0 = rng.normal(size=nb)
        g0 = A @ c0; y0 = (p/2)*np.log(np.abs(g0)/np.abs(g0).max()+1e-3) if t % 4 < 2 else rng.normal(size=m+1)+bump/2
        o = minimize(fun, np.concatenate([c0/np.abs(g0).max(), y0]), jac=True, method='L-BFGS-B', options=dict(maxiter=5000, maxcor=40, ftol=1e-15, gtol=1e-10))
        if -o.fun > best[0]: best = (-o.fun, A @ o.x[:nb], o.x[nb:])
    return best
if __name__ == '__main__':
    for p in (2.5, 3, 4, 8):
        for m in (6, 12, 24, 40):
            out = []
            for d in sorted({1, 2, 3, m//4, m//2, 3*m//4}):
                out.append(f'd={d}: '+' '.join(f'{run(m, d, p, np.exp(-c), 8 if m < 40 else 4)[0]:+.4f}' for c in (.3/d, 1/d, 3/d)))
            print(f'p={p} m={m} (sigma*d = .3, 1, 3): '+'; '.join(out), flush=True)
