# Curated by Paata Ivanisvili
# (C1'): sup of E f (P_r u)^a P_r v / (||f||_p ||u||^a ||v||) * r^{-d}, f in T_d, u >= 0, v real.   For given f,u the best v gives ||P_r(U^a f)||_2.
import numpy as np, sys
from scipy.optimize import minimize
def wh(n):
    H = np.array([[1.]])
    for _ in range(n): H = np.block([[H, H], [H, -H]])
    return H
def run(n, d, p, r, starts=10, seed=0, pos=True):
    N0 = 1 << n; H = wh(n); lev = np.array([bin(i).count('1') for i in range(N0)]); B = H[:, lev >= d]; PP = H @ np.diag(r**lev/N0) @ H; a = 1-2/p; rng = np.random.default_rng(seed); best = (-9e9, None, None); nb = B.shape[1]
    def fun(z):
        f = B @ z[:nb]; y = z[nb:]; u = y*y; U = PP @ u+1e-300; W = U**a; G = PP @ (W*f); nf = np.mean(np.abs(f)**p); nu = np.mean(u*u); ng = np.mean(G*G)
        val = .5*np.log(ng)-np.log(nf)/p-a/2*np.log(nu)-d*np.log(r)
        dG = G/ng/N0; h = PP @ dG; gf = W*h-np.abs(f)**(p-2)*f/nf/N0; gu = PP @ (a*W/U*f*h)-a*u/nu/N0
        return -val, -np.concatenate([B.T @ gf, gu*2*y])
    for t in range(starts):
        c = rng.normal(size=nb)*(rng.random(size=nb) < rng.choice([1, .4])); y = np.abs(rng.normal(size=N0))**rng.choice([.3, 1, 3])
        if t % 2: f = B @ c; y = np.abs(f)**(p/4)*np.exp(.1*rng.normal(size=N0))
        if np.abs(B @ c).max() == 0: continue
        o = minimize(fun, np.concatenate([c, y]), jac=True, method='L-BFGS-B', options=dict(maxiter=6000, maxcor=40, ftol=1e-15, gtol=1e-10))
        if -o.fun > best[0]: best = (-o.fun, B @ o.x[:nb], o.x[nb:]**2)
    return best
if __name__ == '__main__':
    np.set_printoptions(precision=3, suppress=True, linewidth=200)
    for p in (2.5, 3, 4, 8):
        for n, d in ((3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (5, 3), (6, 2), (6, 3)):
            print(f'p={p} n={n} d={d}: log of max ratio  '+'  '.join(f'r={r}: {run(n, d, p, r, 12 if n < 6 else 5)[0]:+.2e}' for r in (.97, .8, .5, .2)), flush=True)
