"""Exact test of the bounds behind V3 and of the improvement (exponent 5/2).
H_n = spherical harmonics of degree n (dimension 2n+1), P_M = projection to the orders |m|<=M about a base point,
Pi_q = projection of the q-fold tensor power to the SO(3)-invariant tensors.
S_q(n,M) = max |Pi_q Phi|^2/|Phi|^2 over tensors Phi with all variables of order <=M.
S_2 = (2M+1)/(2n+1) exactly.  S_4 is the norm of the Gram matrix of P_M^{x4} Omega_l, l=0..2n, where Omega_l is the invariant tensor in H_l x H_l
(H_l inside H_n x H_n); the Clebsch-Gordan vectors are eigenvectors of tridiagonal matrices.
B = (1/2) int kappa^2 tau sin(b) db with the Wigner matrix (d^n_{kl}(b))_{|k|,|l|<=M}: kappa = its norm, tau = maximal square sum of a row; claim S_4 <= B <= C M^3/n^2 (1+log+(n/M^2))."""
import numpy as np, sys
from scipy.linalg import eigh_tridiagonal, eigh
def S4(n, M):
    G = np.zeros((2*n+1, 2*n+1))
    for m in range(0, 2*M+1):
        m1 = np.arange(m-n, n+1); m2 = m-m1
        d = 2*n*(n+1)+2.0*m1*m2; a, b = m1[:-1], m2[:-1]
        e = np.sqrt((n-a)*(n+a+1.0)*(n+b)*(n-b+1.0))
        w, U = eigh_tridiagonal(d, e)                      # eigenvalues l(l+1), l=m..2n, increasing
        assert np.allclose(w, [l*(l+1) for l in range(m, 2*n+1)], atol=1e-6*n*n)
        I = (abs(m1) <= M) & (abs(m2) <= M); A = U[I].T@U[I]
        G[m:, m:] += (1 if m == 0 else 2)*A**2
    s = 1/np.sqrt(2*np.arange(2*n+1)+1.0); G = G*s[:, None]*s[None, :]
    return eigh(G, eigvals_only=True, subset_by_index=[2*n, 2*n])[0]
def B(n, M):
    k = np.arange(-n, n+1); off = 0.5*np.sqrt((n-k[:-1])*(n+k[:-1]+1.0))
    w, U = eigh_tridiagonal(np.zeros(2*n+1), off); w = np.round(w); V = U[n-M:n+M+1]   # J_x; |entries| of exp(-ibJ_x) are |d^n_{kl}(b)|
    x, wt = np.polynomial.legendre.leggauss(1500); t = (x+1)/2; b = np.pi/2*t**2; db = np.pi/2*wt/2*2*t      # b in (0,pi/2), doubled by symmetry
    tot = 0; r = [0, 0, 0]
    for bb, ww in zip(b, db):
        T = (V*np.exp(-1j*bb*w))@V.T; T2 = abs(T)**2; tau = min(1, T2.sum(0).max()); kap2 = min(1, np.linalg.norm(T, 2)**2); D = n*np.sin(bb)
        tot += ww*np.sin(bb)*kap2*tau
        r[0] = max(r[0], tau*D/M); r[1] = max(r[1], kap2*D/M**2)
        if D >= 16*M: r[2] = max(r[2], T2.max()*D)
    return tot, r
if __name__ == "__main__":
    print("  n    M   S_4        B          S_4/(M/n)  S_4 n^2/M^3/(1+log+(n/M^2))  B n^2/M^3/(1+log+)   sup tau D/M  sup kappa^2 D/M^2  sup_{D>=16M}|d|^2 D")
    for n in [int(a) for a in sys.argv[1:]]:
        r = round(n**.5)
        for M in sorted({1, 2, 4, r//2, r, 2*r, 4*r, n//2}):
            if M < 1 or M > n//2: continue
            s = S4(n, M); bb, q = B(n, M); lg = M**3/n**2*(1+max(0, np.log(n/M**2)))
            print("%4d %4d  %.3e  %.3e   %.3f      %.3f                         %.3f              %.2f         %.2f               %.2f" % (n, M, s, bb, s/(M/n), s/lg, bb/lg, q[0], q[1], q[2]))
