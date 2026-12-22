# Curated by Paata Ivanisvili
"""Illustration of Theorem 2' (truncated identity) for a discrete approximation of singular measures.

nu = natural probability measure on the N=4^g points of generation g of a self-similar Cantor set of dimension s in R^2.
For delta well above the smallest scale we compare (direct triple sums over all points)
   I1 = int Q_{x,delta}(nu) dnu(x)       (the pairs in the same cell of generation g are replaced by their
                                          leading term p^{-s-1}[(s+1) r^{1-s} - (s^2-1) r^{-1-s} (e.(y-z))^2],
                                          e=(y-x)/p, integrated exactly by self-similarity)
   I2 = 2(s-1) int |R^s_delta nu|^2 dnu
and print I1, I2, I1-I2 and min_x Q_{x,delta}(nu).  By the proof of Theorem 2' the difference I1-I2 equals
   T = iiint_E B_x - 2(s-1) iiint_E K(x-y).K(x-z),   E={p>delta, q>delta, r<=delta},
which is computed independently by Monte Carlo for the limit measure (random digits), also for much smaller delta.
T stays bounded as delta -> 0 while I2 grows like log(1/delta).  The direct sums have a discretization error that
increases when delta approaches the smallest scale lam^g.
"""
import numpy as np

def cantor(s, g, d=2):
    lam = 4.0**(-1/s)
    P = np.zeros((1, d))
    corners = np.array([[0, 0], [1, 0], [0, 1], [1, 1]], float)*(1-lam)
    for _ in range(g):
        P = (corners[:, None, :] + lam*P[None, :, :]).reshape(-1, d)
    return P, lam

def self_energy(P, s, lam, g):
    """e0 = iint r^{1-s}, E_ij = iint u_i u_j r^{-1-s}, u=y-z, for the limit measure; then scaled to one cell of generation g"""
    N = len(P); n = N//4
    first = np.arange(N)//n                              # index of the first-generation cell
    U = P[:, None, :]-P[None, :, :]; D = np.sqrt((U**2).sum(-1))
    m = first[:, None] != first[None, :]
    e0 = (D[m]**(1-s)).sum()/N**2/(1-lam)
    E = np.einsum('ki,kj,k->ij', U[m], U[m], D[m]**(-1-s))/N**2/(1-lam)
    f = 4.0**(-2*g)*lam**(g*(1-s))
    return e0*f, E*f

def T_mc(s, k, delta, lam, n=2000000, depth=30, seed=1):
    """Monte Carlo for T with delta=lam^k*(1-2 lam)*0.9: r<=delta forces y,z into one cell of generation k+1"""
    rng = np.random.default_rng(seed)
    m = k+2                                             # number of strata for x: common digits with y
    sc = (1-lam)*lam**np.arange(depth)
    dig = lambda: rng.integers(0, 2, size=(n, depth, 2))
    y = dig(); z = dig(); x = dig()
    z[:, :k+1] = y[:, :k+1]; wz = 4.0**(-(k+1))
    j = rng.integers(0, m, size=n)                      # x agrees with y in exactly j digits (j<=k) or in at least k+1
    idx = np.arange(depth)[None, :]
    same = idx < j[:, None]
    x = np.where(same[:, :, None], y, x)
    jj = np.where(j <= k)[0]
    flip = rng.integers(1, 4, size=len(jj))             # a different digit pair at place j
    yj = y[jj, j[jj]]
    code = (yj[:, 0]+2*yj[:, 1]) ^ flip
    x[jj, j[jj], 0] = code & 1; x[jj, j[jj], 1] = code >> 1
    wx = np.where(j <= k, 4.0**(-j.astype(float))*0.75, 4.0**(-(k+1.0)))*m
    X, Y, Z = [np.einsum('nki,k->ni', a, sc) for a in (x, y, z)]
    U = Y-X; V = Z-X; D = Y-Z
    p = np.sqrt((U**2).sum(1)); q = np.sqrt((V**2).sum(1)); r = np.sqrt((D**2).sum(1))
    ok = (p > delta) & (q > delta) & (r <= delta) & (r > 0)
    U, V, D, p, q, r, wx = U[ok], V[ok], D[ok], p[ok], q[ok], r[ok], wx[ok]
    Py = (U*D).sum(1)*p**(-s-1)*r**(-s-1); Pz = -(V*D).sum(1)*q**(-s-1)*r**(-s-1)
    Px = (U*V).sum(1)*p**(-s-1)*q**(-s-1)
    B = p**(-s-1)*(r**(1-s)-q**(1-s))+q**(-s-1)*(r**(1-s)-p**(1-s))+(s-1)*(Py+Pz)
    f = (B-2*(s-1)*Px)*wx*wz
    return f.sum()/n, np.sqrt((f**2).sum())/n

def test(P, w, s, delta, e0, E):
    N = len(P)
    D = np.sqrt(((P[:, None, :]-P[None, :, :])**2).sum(-1))
    R1 = np.where(D > 0, D, 1.0)**(1-s); np.fill_diagonal(R1, 0.0)          # r^{1-s}, diagonal omitted
    Rm = np.where(D > 0, D, 1.0)**(-s-1); np.fill_diagonal(Rm, 0.0)
    I1 = 0; I2 = 0; mn = 1e9
    off = ~np.eye(N, dtype=bool)
    for i in range(N):
        p = D[i]; J = np.where(p > delta)[0]
        if len(J) == 0:
            continue
        pj = p[J]; U = P[J]-P[i]
        K = U*(pj**(-s-1))[:, None]                                         # K(y-x)
        Rf = -(w[J][:, None]*K).sum(0)                                      # int K(x-y)
        I2 += w[i]*(Rf@Rf)
        r1 = R1[np.ix_(J, J)]; rm = Rm[np.ix_(J, J)]; o = off[np.ix_(J, J)]
        q1 = pj**(1-s); a = pj**(-s-1)
        B = a[:, None]*(r1-q1[None, :]) + a[None, :]*(r1-q1[:, None])
        G = K@U.T                                                           # K(y-x).(z-x)
        KU = (K*U).sum(1)
        # K(y-x).K(y-z) = [K(y-x).(y-x) - K(y-x).(z-x)] r^{-s-1}
        B += (s-1)*rm*((KU[:, None]-G) + (KU[None, :]-G.T))
        B = np.where(o, B, 0.0)
        e = U/pj[:, None]
        diag = (pj**(-s-1)*((s+1)*e0-(s*s-1)*np.einsum('ki,ij,kj->k', e, E, e))).sum()
        q = w[J]@B@w[J] + diag
        mn = min(mn, q); I1 += w[i]*q
    return I1, 2*(s-1)*I2, mn

if __name__ == "__main__":
    for s, ks in ((1.3, 3), (1.6, 2)):
        P, lam = cantor(s, 5); w = np.full(len(P), 1/len(P))
        print("Cantor set, d=2, s=%.1f, N=%d, ratio %.4f" % (s, len(P), lam))
        e0, E = self_energy(P, s, lam, 5)
        for k in range(0, 9):
            dl = lam**k*(1-2*lam)*0.9
            T, err = T_mc(s, k, dl, lam)
            if k < ks:
                I1, I2, mn = test(P, w, s, dl, e0, E)
                print("  k=%d delta=%.2e  I1=%8.4f  I2=%8.4f  I1-I2=%7.4f  min Q=%7.4f | Monte Carlo T=%7.4f +- %.4f" % (k, dl, I1, I2, I1-I2, mn, T, err), flush=True)
            else:
                print("  k=%d delta=%.2e  Monte Carlo T=%7.4f +- %.4f" % (k, dl, T, err), flush=True)
