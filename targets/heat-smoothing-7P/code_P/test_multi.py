# Curated by Paata Ivanisvili
# Joint convexity of M_f(t_1..t_n) on the cube {-1,1}^n: Hessian H_ij = 2 <y_i,(1+B)(1-B)^{-1} y_j> at the global maximiser; smallest eigenvalue / trace.
import numpy as np, time, sys
from test_CVX import M
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=4, suppress=True, linewidth=170)
class MM(M):
    def valt(s, f, t, y0s):
        from scipy.optimize import minimize
        PP = s.H @ np.diag(np.exp(-s.bits @ t)/s.N0) @ s.H; a = s.a
        def fun(y): u = y*y; U = PP @ u+1e-300; W = U**a; G = PP @ (W*f); nu = np.mean(u*u); ng = np.mean(G*G); h = PP @ (G/ng/s.N0); return -(.5*np.log(ng)-a/2*np.log(nu)), -(PP @ (a*W/U*f*h)-a*u/nu/s.N0)*2*y
        b = (9e9, None)
        for y0 in y0s:
            o = minimize(fun, y0, jac=True, method='L-BFGS-B', options=dict(maxiter=2000, ftol=1e-16, gtol=1e-12))
            if o.fun < b[0]: b = (o.fun, o.x)
        return -b[0], b[1], PP
for n in (2, 3):
    for p in (2.5, 4, 10):
        w = (9,); c = neg = sk = 0; t0 = time.time(); m = MM(n, p); m.bits = np.array([[(i >> j) & 1 for j in range(n)] for i in range(m.N0)], float); N0 = m.N0; a = m.a; Ns = [m.H @ np.diag(m.bits[:, j]/N0) @ m.H for j in range(n)]
        while time.time()-t0 < 40:
            f = rng.normal(size=N0)*np.exp(rng.normal(size=N0)*rng.choice([0, 1])); t = np.exp(rng.uniform(-3, .7, size=n)); v0, y, PP = m.valt(f, t, [np.abs(f)**(p/4)+1e-3]+[np.abs(rng.normal(size=N0))**rng.choice([.4, 1, 3]) for _ in range(5)])
            u = y*y; u /= np.sqrt(np.mean(u*u)); 
            if u.min() < 1e-4: sk += 1; continue
            U = PP @ u; v = PP @ (f*U**a); lam = np.sqrt(np.mean(v*v)); v /= lam; V = PP @ v; T = PP @ np.diag(f*U**(a-1)/lam) @ PP; C = PP @ np.diag(f*U**(a-2)*V/lam) @ PP; B = np.block([[-(1-a)*C, np.sqrt(a)*T], [np.sqrt(a)*T, np.zeros((N0, N0))]]); e1 = np.concatenate([u, 0*u])/np.sqrt(N0); e2 = np.concatenate([0*u, v])/np.sqrt(N0); Q = np.eye(2*N0)-np.outer(e1, e1)-np.outer(e2, e2); B = Q @ (B+B.T)/2 @ Q
            Y = np.stack([Q @ np.concatenate([np.sqrt(a)*(Nj @ u), Nj @ v]) for Nj in Ns], 1)/np.sqrt(N0); H = 4*Y.T @ np.linalg.solve(np.eye(2*N0)-B+1e-12*np.eye(2*N0), Y)-2*Y.T @ Y; e = np.linalg.eigvalsh((H+H.T)/2); r = e[0]/np.trace(Y.T @ Y); c += 1; neg += r < -1e-7
            if r < w[0]: ev, EV = np.linalg.eigh((H+H.T)/2); w = (r, t, EV[:, 0], f, u.min())
        print(f'n={n} p={p}: cases {c} (skipped {sk}), Hessian not PSD: {neg}, min normalised eigenvalue {w[0]:+.5f}, t={w[1]}, direction {w[2]}', flush=True)
