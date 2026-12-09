"""Hostile audit B: independent re-implementation (no code shared with code_B) of the two-cluster Gram-Schmidt
values of constructor_B.md Table A (L = 3) for small n.  Gram matrix of U_0..U_{n-1}, e^{iLam t}U_0..e^{iLam t}U_{n-1}
in L^2(W_3) computed by Gauss quadrature for the weight (2/pi)(1-t^2)^{1/2} (Chebyshev 2nd kind nodes), not by the
Bessel cross-Gram formula; Cholesky and evaluation in mpmath.  Writes independent_gs.txt.  Evidence only."""
import os
import mpmath as mp

def gs_sup(n, D, L=3, dps=80, ngrid=161):
    mp.mp.dps = dps
    Lam = mp.mpf(D)*L/2
    M = int(2*n + Lam + 120)
    nodes = [mp.cos(j*mp.pi/(M + 1)) for j in range(1, M + 1)]
    wts = [2*mp.sin(j*mp.pi/(M + 1))**2/(M + 1) for j in range(1, M + 1)]
    def basis(t):
        th = mp.acos(t); s = mp.sin(th)
        U = [mp.sin((k + 1)*th)/s for k in range(n)]
        e = mp.expj(Lam*t)
        return U + [e*u for u in U]
    N = 2*n
    G = mp.zeros(N, N)
    for t, w in zip(nodes, wts):
        f = basis(t)
        for a in range(N):
            fa = f[a]
            for b in range(N):
                G[a, b] += w*f[b]*mp.conj(fa)       # G[a,b] = <f_b, f_a>
    Lc = mp.cholesky(G)
    Li = mp.inverse(Lc)
    sup = 0
    for i in range(ngrid):
        t = -mp.mpf(1)/L + 2*mp.mpf(i)/((ngrid - 1)*L)
        f = basis(t)
        for m in range(N):
            v = abs(mp.fsum(mp.conj(Li[m, j])*f[j] for j in range(m + 1)))
            sup = max(sup, v)
    return float(sup)

if __name__ == "__main__":
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "independent_gs.txt"), "w")
    for n, r, ref in ((8, 1.0, 1.2881), (8, 3.0, 1.1667), (16, 1.0, 1.4769), (16, 3.0, 1.2231)):
        v = gs_sup(n, r*n)
        s = f"n={n} D/n={r}: independent GS sup (161-pt grid) = {v:.4f};  code_B two_cluster_gs_L3_a.txt: {ref}"
        print(s, flush=True); out.write(s + "\n")
    out.close()
