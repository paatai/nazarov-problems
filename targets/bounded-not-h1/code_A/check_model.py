# Curated by Paata Ivanisvili
# Sanity check (numerical evidence only, not part of any proof) for constructor_A.md, target bounded-not-h1.
# A = diag(+2^-n, -2^-n), n = 0..N-1;  G(x) = L x + B(x,x) with random L (non-symmetric, norm q) and random bounded bilinear B.
# Solves  x = U kappa + S(G(x))  (Section 9 of the report) by iteration on a geometric time grid, with the exact
# integrator for piecewise linear G(x(t)).  Expected (Theorems 1 and 3):
#   kappa_n = eps 2^(-n/2)        (in Ran A_+^(s-1/2) for all s<1, not in Ran A_+^(1/2)):  int_0^1 |x'|^2 grows linearly in N,
#                                  while sup|x| and the H^s seminorm (s<1) stay bounded;
#   kappa_n = eps 2^(-n/2)/(n+1)  (in Ran A_+^(1/2)):  int_0^1 |x'|^2 stays bounded.
import numpy as np
rng_master = 20261221

def setup(N, q, seed=rng_master):
    rng = np.random.default_rng(seed)
    Nmax = 24
    # the same random tensors for all N (truncations of one fixed problem)
    def ortho(n):
        Q, _ = np.linalg.qr(rng.standard_normal((n, n))); return Q
    L = np.zeros((2*Nmax, 2*Nmax))
    L = 0.5*ortho(2*Nmax) + 0.5*ortho(2*Nmax)
    L *= q/np.linalg.norm(L, 2)
    r = 6
    u = rng.standard_normal((r, 2*Nmax)); u /= np.linalg.norm(u, axis=1)[:, None]
    R = [ortho(2*Nmax) for _ in range(r)]
    idx = np.concatenate([np.arange(N), Nmax+np.arange(N)])
    L = L[np.ix_(idx, idx)]
    u = u[:, idx]; R = [Q[np.ix_(idx, idx)] for Q in R]
    def G(x):                       # x: (time, modes);  |B(x,x)| <= sum_k |<u_k,x>| |x|
        y = x @ L.T
        for k in range(r):
            y = y + (x @ u[k])[:, None]*(x @ R[k].T)
        return y
    return G

def solve(N, kappa, q, iters=200):
    G = setup(N, q)
    a = 2.0**(-np.arange(N))
    t = np.concatenate([[0.0], np.geomspace(2.0**(-N-6), 40.0, 60*(N+12))])
    d = np.diff(t)
    ep = np.exp(-d[:, None]/a[None, :])
    x = np.zeros((len(t), 2*N))
    for it in range(iters):
        g = G(x)
        sig = np.diff(g, axis=0)/d[:, None]
        e = np.zeros_like(g)                    # e = y - g
        e[0, :N] = kappa
        for j in range(len(d)):                 # stable modes, forward
            e[j+1, :N] = ep[j]*e[j, :N] - a*sig[j, :N]*(1-ep[j])
        for j in range(len(d)-1, -1, -1):       # unstable modes, backward
            e[j, N:] = ep[j]*e[j+1, N:] + a*sig[j, N:]*(1-ep[j])
        xn = g + e
        err = np.abs(xn-x).max(); x = xn
        if err < 1e-13: break
    g = G(x); e = x-g
    dx = np.concatenate([-e[:, :N]/a, e[:, N:]/a], axis=1)
    return t, x, dx, g, it, err

def l2sq(t, f2, tmax=None):
    m = np.ones(len(t), bool) if tmax is None else t <= tmax
    return np.trapezoid(f2[m], t[m])

def hs_semi_sq(t, x, s):
    hs = np.geomspace(2.0**-30, 40.0, 260); vals = []
    for h in hs:
        grid = np.concatenate([t, t+h]); grid = np.unique(np.clip(grid, 0, t[-1]))
        X1 = np.stack([np.interp(grid+h, t, x[:, k]) for k in range(x.shape[1])], 1)
        X0 = np.stack([np.interp(grid, t, x[:, k]) for k in range(x.shape[1])], 1)
        vals.append(np.trapezoid(((X1-X0)**2).sum(1), grid))
    vals = np.array(vals)
    return 2*np.trapezoid(vals*hs**(-2*s), np.log(hs))

if __name__ == "__main__":
    eps = 0.02
    for q in (0.0, 0.5):
        for name, dec in (("kappa_n = eps 2^(-n/2)      ", lambda n: 1.0), ("kappa_n = eps 2^(-n/2)/(n+1)", lambda n: 1/(n+1.0))):
            print(f"\n||L|| = {q},  {name}")
            print("  N   iter  resid     sup|x|/eps  int_0^1|x'|^2/eps^2   |A^-1/2 kappa|^2/(2 eps^2)  [x]_0.75^2/eps^2  |x(8)|/eps")
            for N in (4, 8, 12, 16):
                n = np.arange(N); kap = eps*2.0**(-n/2)*np.array([dec(k) for k in n])
                t, x, dx, g, it, err = solve(N, kap, q)
                nx = np.sqrt((x**2).sum(1))
                print(f" {N:3d}  {it:4d}  {err:.1e}  {nx.max()/eps:9.4f}  {l2sq(t,(dx**2).sum(1),1.0)/eps**2:14.4f}"
                      f"        {(2.0**n*kap**2).sum()/2/eps**2:14.4f}      {hs_semi_sq(t,x,0.75)/eps**2:14.4f}   {np.interp(8.0,t,nx)/eps:.2e}")
