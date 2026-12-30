# Curated by Paata Ivanisvili
# Section 8 on a real Leja sequence (boundary of a square, diameter 1): Lemma 8.2, (8.5), Step 2 and Step 3 of Lemma 8.3.
# For discs of radius eps << separation the Green function is computed with point masses at the centres (error O(eps/sep)).
import numpy as np
rng = np.random.default_rng(3)
n = 200
side = 1/np.sqrt(2)
M = 1500
s = (np.arange(M)+0.5)/M*side
grid = np.concatenate([s, side+1j*s, 1j*side+s, 1j*s])
# Leja points
x = np.zeros(n+1, complex)
x[0] = grid[rng.integers(len(grid))]
lw = np.zeros(len(grid))
lnorm = np.zeros(n+1)
for j in range(n+1):
    if j > 0:
        i = np.argmax(lw)
        x[j] = grid[i]
        lnorm[j] = lw[i]
    with np.errstate(divide='ignore'):
        lw = lw+np.log(np.abs(grid-x[j]))
D = np.abs(x[:, None]-x[None, :])+np.eye(n+1)*9
sep = D.min()
eps = min(sep, 1/n)**2/n
kap1 = np.log(2*(sep/3)/eps)
print("n", n, "sep", sep, "eps", eps, "kappa_1 =", kap1)
LD = np.log(np.abs(x[:, None]-x[None, :])+np.eye(n+1)*eps)


def solve(idx, y):
    """hitting probabilities p_j of the discs idx from the points y (array); returns p (len idx x len y), G=g_E(y,inf)"""
    k = len(idx)
    A = np.zeros((k+1, k+1))
    A[:k, :k] = LD[np.ix_(idx, idx)]
    A[:k, k] = 1
    A[k, :k] = 1
    rhs = np.vstack([np.log(np.abs(x[idx][:, None]-y[None, :])), np.ones(len(y))])
    sol = np.linalg.solve(A, rhs)
    return sol[:k], sol[k]


def green(idx, p, G, z, y):
    """g_E(z,y) for points z (rows) and poles y (cols)"""
    return np.log(np.abs(z[:, None]-x[idx][None, :])) @ p-np.log(np.abs(z[:, None]-y[None, :]))+G[None, :]


for N in [50, 128, 200]:
    # test points y on the grid, away from nodes: random points and the worst point of w_N
    with np.errstate(divide='ignore'):
        lwN = np.log(np.abs(grid[:, None]-x[None, :N])).sum(1)
    d = np.abs(grid[:, None]-x[None, :N+1]).min(1)
    ok = d > 5*eps
    cand = np.where(ok)[0]
    ys = np.concatenate([grid[cand[np.argsort(lwN[cand])[:3]]], grid[rng.choice(cand, 5)]])
    lhs = lnorm[N]-np.array([np.log(np.abs(y-x[:N])).sum() for y in ys])
    ny = len(ys)
    gam = np.zeros((N, ny))
    pm = np.zeros((N, ny))
    Gnext = {}
    for m in range(N-1, -1, -1):
        idx = np.arange(m+1, N+1)
        p, G = solve(idx, ys)
        gam[m] = green(idx, p, G, x[m:m+1], ys)[0]
        idx2 = np.arange(m, N+1)
        p2, G2 = solve(idx2, ys)
        pm[m] = p2[0]
        # g_{E_{m+1}}(x_i,x_m) for i<m
        if m > 0:
            pp, GG = solve(idx, x[m:m+1])
            Gnext[m] = green(idx, pp, GG, x[:m], x[m:m+1])[:, 0]
    r = gam/pm/kap1
    print(f"N={N}: (8.5) gamma/(kappa_1 p) in [{r.min():.3f},{r.max():.3f}] (claimed [1,4])")
    print("   Lemma 8.2: max( log(|w_N|/|w_N(y)|) - sum gamma - 1 ) =", (lhs-gam.sum(0)-1).max(), "; largest lhs", lhs.max(), "; sum gamma", gam.sum(0).max())
    b = 1
    while N-b > 0:
        I = np.arange(max(N-2*b, 0), N-b)
        am = np.array([Gnext[m][I[I < m]].sum() if m > 0 else 0 for m in I])
        # Psi_{N'}
        idx = np.arange(N-b, N+1)
        p, G = solve(idx, ys)
        Psi = green(idx, p, G, x[I], ys).sum(0)
        lhs2 = (gam[I]*am[:, None]).sum(0)
        worst = (lhs2/(8*kap1*Psi)).max()
        # second moment: for every threshold h and dyadic class sum p <= 1+8h/kappa_1
        w3 = 0
        for h in np.quantile(am, [.25, .5, .75, 1])+1e-9:
            for iy in range(ny):
                q = pm[I, iy]
                for k in range(0, 12):
                    sel = (am < h) & (q > 2.0**(-k-1)) & (q <= 2.0**(-k))
                    w3 = max(w3, q[sel].sum()/(1+8*h/kap1))
        print(f"   block |I|={len(I):4d}: sum gamma={gam[I].sum(0).max():7.3f}  Psi={Psi.max():7.3f} (>= sum gamma: {bool((Psi >= gam[I].sum(0)-1e-6).all())})  "
              f"Step2 ratio={worst:.3f} (<=1)  Step3 ratio={w3:.3f} (<=1)")
        b *= 2
