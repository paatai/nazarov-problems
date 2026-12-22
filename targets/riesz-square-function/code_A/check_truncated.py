# Curated by Paata Ivanisvili
"""Illustration of Theorem 2' (truncated identity) for a discrete approximation of singular measures.

nu = natural probability measure on the N=4^g points of generation g of a self-similar Cantor set of dimension s in R^2.
For delta well above the smallest scale we compare
   I1 = int Q_{x,delta}(nu) dnu(x)       (the pairs in the same cell of generation g are replaced by their
                                          leading term p^{-s-1}[(s+1) r^{1-s} - (s^2-1) r^{-1-s} (e.(y-z))^2],
                                          e=(y-x)/p, integrated exactly by self-similarity)
   I2 = 2(s-1) int |R^s_delta nu|^2 dnu
and print I1, I2, I1-I2 and min_x Q_{x,delta}(nu).  Theorem 2' says that I1-I2 stays bounded as delta -> 0
while I2 grows like log(1/delta) for the Cantor measure; and Q_{x,delta} >= 0 (up to the discretization).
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
    for s in (1.3, 1.6):
        P, lam = cantor(s, 5); w = np.full(len(P), 1/len(P))
        print("Cantor set, d=2, s=%.1f, N=%d, ratio %.4f" % (s, len(P), lam))
        e0, E = self_energy(P, s, lam, 5)
        for k in range(0, 4):
            dl = lam**k*(1-2*lam)*0.9
            I1, I2, mn = test(P, w, s, dl, e0, E)
            print("  delta=%.4f  I1=%9.4f  I2=%9.4f  I1-I2=%8.4f  min Q=%8.4f" % (dl, I1, I2, I1-I2, mn), flush=True)
