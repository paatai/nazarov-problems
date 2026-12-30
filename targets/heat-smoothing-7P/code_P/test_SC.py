# Curated by Paata Ivanisvili
# (SC): min over f in T_d on {-1,1}^n of [<NR,R> + alpha <N|R|,|R|>] / (d ||R||^2), R = |f|^{p/2} sgn f.
import numpy as np, sys
from scipy.optimize import minimize
def wh(n):
    H = np.array([[1.]])
    for _ in range(n): H = np.block([[H, H], [H, -H]])
    return H
def run(n, d, p, starts=30, seed=0):
    N0 = 1 << n; H = wh(n); lev = np.array([bin(i).count('1') for i in range(N0)]); B = H[:, lev >= d]; NN = H @ np.diag(lev/N0) @ H; a = 1-2/p; rng = np.random.default_rng(seed); best = (9e9, None)
    def fun(c):
        f = B @ c; e = 1e-14*np.mean(f*f); u = (f*f+e); Rp = u**(p/4); R = np.sign(f)*Rp; S = (Rp**2).sum(); NR = NN @ R; NP = NN @ Rp; q = (R @ NR+a*Rp @ NP)/(d*S)
        g = 2*NR*np.sign(f)+2*a*NP-2*q*d*Rp; dR = (p/2)*u**(p/4-1)*f        # derivative of Rp with respect to f
        return q, B.T @ (g*dR)/(d*S)
    for t in range(starts):
        c0 = rng.normal(size=B.shape[1])*rng.choice([1, 1, .3], size=B.shape[1]); 
        if t % 3 == 1: c0 *= rng.random(size=c0.size) < .3
        if t % 3 == 2: c0 = np.linalg.lstsq(B, np.exp(rng.normal()*2*(H[:, [1 << i for i in range(n)]] @ rng.normal(size=n))), rcond=None)[0]
        if np.abs(B @ c0).max() == 0: continue
        o = minimize(fun, c0/np.abs(B @ c0).max(), jac=True, method='L-BFGS-B', options=dict(maxiter=4000, maxcor=30, ftol=1e-15, gtol=1e-10))
        if o.fun < best[0]: best = (o.fun, B @ o.x)
    return best
if __name__ == '__main__':
    for p in (2.2, 3, 4, 8):
        for n in (2, 3, 4, 5, 6):
            out = []
            for d in range(1, n):
                v, f = run(n, d, p, 24 if n < 6 else 12); out.append(f'd={d}: {v:.6f}')
            print(f'p={p} n={n}: '+'  '.join(out), flush=True)
