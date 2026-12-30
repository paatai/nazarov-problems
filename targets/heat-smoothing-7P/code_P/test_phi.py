# Curated by Paata Ivanisvili
# Joint convexity of M_f in log p_j, P = V diag(p) V^T: Hessian over all directions D = V diag(phi) V^T; P = exp(-sN) Markov or P general entrywise positive with P1=1 or P arbitrary entrywise positive.
import numpy as np, time, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=4, suppress=True, linewidth=170)
def hess(PP, V, f, a, ns=6):
    K = len(f)
    def fun(y): u = y*y; U = PP @ u+1e-300; W = U**a; G = PP @ (W*f); nu = u @ u; ng = G @ G; h = PP @ (G/ng); return -(.5*np.log(ng)-a/2*np.log(nu)), -(PP @ (a*W/U*f*h)-a*u/nu)*2*y
    b = (9e9, None)
    for y0 in [np.abs(f)**(1/(1-a)/2 if a < .95 else 10)+1e-3]+[np.abs(rng.normal(size=K))**rng.choice([.4, 1, 3]) for _ in range(ns)]:
        o = minimize(fun, y0, jac=True, method='L-BFGS-B', options=dict(maxiter=2000, ftol=1e-16, gtol=1e-12))
        if o.fun < b[0]: b = (o.fun, o.x)
    u = b[1]**2; u /= np.linalg.norm(u)
    if u.min() < 1e-4: return None
    U = PP @ u; v = PP @ (f*U**a); lam = np.linalg.norm(v); v /= lam; Vv = PP @ v; T = PP @ np.diag(f*U**(a-1)/lam) @ PP; C = PP @ np.diag(f*U**(a-2)*Vv/lam) @ PP; B = np.block([[-(1-a)*C, np.sqrt(a)*T], [np.sqrt(a)*T, np.zeros((K, K))]]); e1 = np.concatenate([u, 0*u]); e2 = np.concatenate([0*u, v]); Q = np.eye(2*K)-np.outer(e1, e1)-np.outer(e2, e2); B = Q @ (B+B.T)/2 @ Q
    Y = np.stack([Q @ np.concatenate([np.sqrt(a)*V[:, j]*(V[:, j] @ u), V[:, j]*(V[:, j] @ v)]) for j in range(K)], 1); H = 4*Y.T @ np.linalg.solve(np.eye(2*K)-B+1e-12*np.eye(2*K), Y)-2*Y.T @ Y; e, E = np.linalg.eigh((H+H.T)/2); return e[0]/np.trace(Y.T @ Y), E[:, 0], u, v
for kind in ('markov', 'pos', 'pos,P1=1'):
    for K in (3, 4):
        w = (9,); c = neg = sk = 0; t0 = time.time()
        while time.time()-t0 < 44:
            a = float(rng.choice([.2, .5, .8])); A = np.exp(rng.normal(size=(K, K))*1.5)*(rng.random((K, K)) < .8); A = np.triu(A, 1); A = A+A.T; L = np.diag(A.sum(1))-A; ev, V = np.linalg.eigh(L)
            if ev[-1] < 1e-9: continue
            if kind == 'markov': PP = V @ np.diag(np.exp(-ev/ev[-1]*np.exp(rng.uniform(-2, 1.3)))) @ V.T
            elif kind == 'pos': S = np.exp(rng.normal(size=(K, K))); PP = S @ S.T; ev, V = np.linalg.eigh(PP)
            else: PP = np.eye(K)-L/ev[-1]*rng.uniform(.3, .95)
            if np.linalg.eigvalsh(PP)[0] < 1e-6: continue
            f = rng.normal(size=K)*np.exp(rng.normal(size=K)*rng.choice([0, 1])); r = hess(PP, V, f, a)
            if r is None: sk += 1; continue
            c += 1; neg += r[0] < -1e-7
            if r[0] < w[0]: w = (r[0], a, f, r[2], r[3], r[1])
        print(f'{kind} K={K}: cases {c} (skipped {sk}), not PSD {neg}, min {w[0]:+.5f} alpha {w[1]} f {w[2]} u {w[3]} v {w[4]} direction {w[5]}', flush=True)
