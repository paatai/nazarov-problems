# Curated by Paata Ivanisvili
"""Theorem 4 of constructor_A3.md on explicit bodies of revolution (no position needed: D(M) and delta(K,M) are linearly invariant).
K has the prescribed density f of S_K (explicit h_K); A_K = mean of rho_K^{n-1} over great subspheres, h_M = 1/A_K; |M| from the boundary points of M.
D(M) = -log(E rho_M^n E h_M^{-n}), delta(K,M) = n log E[h_M f] - (n-1) log E[h_K f] - log E rho_M^n.
Part 1: f = 1 + e P_k (small e): D/delta against the second order prediction n(E_k/2-n)(n-1)^2 lam_k^2 / ((n/2)(E_k-n+1)(1+(n-1)lam_k)^2); for k = 4 this is 6/((n+3)(n+4)).  Part 2: large deviations from the ball: n^2 D/delta."""
from revolution import *
def radon(R, F, m=3000):
    x = (np.arange(m)+.5)/m*np.pi/2; w = np.exp((R.n-3)*np.log(np.cos(x))); w /= w.sum(); t = np.sin(x); out = np.empty(len(R.th))
    for i in range(0, len(R.th), 400): out[i:i+400] = (F(np.arccos(np.clip(np.outer(R.sn[i:i+400], t), 0, 1)))*w).sum(1)
    return out
def P(k, n, x):
    p, c = np.ones_like(x), x.copy()
    for j in range(1, k): p, c = c, ((2*j+n-2)*x*c-j*p)/(j+n-2)
    return c
def lam(k, n):
    r = (-1)**(k//2)
    for i in range(1, k, 2): r *= i
    for i in range(n-1, n+k-2, 2): r /= i
    return r
def deficits(R, f):
    n = R.n; h, rho = R.body(f); lr = np.log(rho); c = lr.max(); A = radon(R, lambda t: np.exp((n-1)*(np.interp(t, R.th, lr)-c))); A = A/R.E(A); hM = 1/A; dh = np.gradient(hM, R.th, edge_order=2); dh[0] = dh[-1] = 0
    X, Y = hM*R.sn+dh*R.cs, hM*R.cs-dh*R.sn; al, ro = np.arctan2(X, Y), np.hypot(X, Y); o = np.argsort(al, kind='stable'); lM = np.interp(R.th, al[o], np.log(ro[o])); vM = R.E(np.exp(n*lM)); D = -np.log(vM*R.E(A**n)); d = n*np.log(R.E(hM*f))-(n-1)*np.log(R.E(h*f))-np.log(vM); return D, d, A
if __name__ == "__main__":
    print("Part 1: small perturbations"); 
    for n in (3, 4, 5, 10, 30):
        R = Rev(n, 12001)
        for k in (4, 6, 8):
            e = {4: .02, 6: .02, 8: .02}[k]; D, d, A = deficits(R, 1+e*P(k, n, R.cs)); E = k*(k+n-2); L = lam(k, n); pr = (E/2-n)*(n-1)**2*L*L/(.5*(E-n+1)*(1+(n-1)*L)**2)
            print("n=%2d k=%d: D(M) %.3e delta %.3e  D/delta %.5f  prediction %.5f%s" % (n, k, D, d, D/d, pr, "  = 6/((n+3)(n+4)) = %.5f" % (6/(n+3)/(n+4)) if k == 4 else ""))
    print("Part 2: large deviations; f = exp(s P_k), f = (sin^p + a cos^p)^(-s) and bumps"); best = {}
    for n in (3, 4, 5, 8, 16, 32, 64):
        R = Rev(n, 6001); out = []
        F = [("exp %.1f P%d" % (s, k), np.exp(s*P(k, n, R.cs))) for k in (2, 4, 6) for s in (-3, -1, 1, 3)]+[("lp p=%.1f a=%.1f s=%.1f" % (p, a, s), (R.sn**p+a*R.cs**p)**(-s)) for p in (1.2, 4, 12) for a in (.5, 2) for s in (1, (n+1)/p)]+[("pole %.1f" % c, 1+c*np.exp(-(R.th/.4)**2)) for c in (-.9, 5, 50)]+[("equator %.1f" % c, 1+c*np.exp(-((R.th-np.pi/2)*n**.5)**2)) for c in (-.9, 5, 50)]
        for nm, f in F:
            D, d, A = deficits(R, f); out.append((D/d if d > 1e-7 else 0, nm, D, d))
        out.sort(reverse=True); print("n=%2d: largest D/delta:" % n, "; ".join("%.4f (n^2 D/delta %.2f, %s, D %.1e, delta %.1e)" % (r, n*n*r, nm, D, d) for r, nm, D, d in out[:3]), "| min D %.1e min delta %.1e" % (min(o[2] for o in out), min(o[3] for o in out)), flush=True)
