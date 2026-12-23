"""Curated by Paata Ivanisvili
Floating-point control of Sections 4-6 of blind_reconstruction_A4.md, independent of certificate.py and of the reduction in Proposition 5.1:
B_k(M,lambda) of (4.1) is evaluated directly for M on a grid of [1,q], lambda = theta*lam0, all even k <= 4000 (|mu_k| by Gamma functions).  Then the largest R for which the criterion
(best lam0) works, and the same for q = 1+n^2/c: the smallest c."""
import numpy as np
from scipy.special import gammaln
k = np.arange(4, 4001, 2)
def data(n): j = k/2; return np.where(k % 4 == 0, 1, -1)*np.exp(gammaln(j+.5)-gammaln(.5)+gammaln((n-1)/2)-gammaln(j+(n-1)/2)), k*(k+n-2.0)
def minB(n, tau, lam0, NM=401):
    R = np.exp(tau); q = np.exp((n-1)*tau); C = R*tau/(1-np.exp(-tau)); A3 = (n-1)**2*(R+(n-1)*C)/(1-n*tau) if lam0 > 0 else 0.0; mu, E = data(n); M = np.linspace(1, q, NM)[:, None]
    ell = np.where(M > 1, np.log(M)/np.maximum(M-1, 1e-300), 1.0); th = (q-M)/(M*(q-1)); lam = th*lam0
    B = ell+(n-1)*mu-(n-1)*(M-1)*R/2*mu**2+E*mu*((q-M)/M*C+lam*M*A3/(n-1))+lam*E; i = np.unravel_index(B.argmin(), B.shape); return B[i], M[i[0], 0], k[i[1]]
def works(n, tau): return any(minB(n, tau, l, 9)[0] > 0 for l in (np.linspace(0, 0.006, 61) if n < 6 else [0.0]))
if __name__ == "__main__":
    for n, R, l in ((3, 1.0036, .00282), (4, 1.0185, .003185), (5, 1.0335, .00069), (6, 1.044, 0.0)): b = minB(n, np.log(R), l); print(f"n={n}: R={R}: min over M, k of B_k(M,lambda) = {b[0]:.5f} at M={b[1]:.4f}, k={b[2]}")
    b = [minB(n, np.log1p(n*n/140)/(n-1), 0.0) for n in range(7, 401)]; i = int(np.argmin([x[0]*(1 if x[1] == 1 else 1) for x in b])); print(f"n=7..400, q=1+n^2/140: min over n, M, k of B_k(M,0) = {b[i][0]:.6f} at n={i+7}, M={b[i][1]:.3f}, k={b[i][2]}; min over n of M*B_k: {min(x[0]*x[1] for x in b):.4f}")
    for n in (3, 4, 5, 6):
        lo, hi = 0.0, 0.06
        for _ in range(18): t = (lo+hi)/2; lo, hi = (t, hi) if works(n, t) else (lo, t)
        print(f"n={n}: largest R of the criterion {np.exp(lo):.5f}")
    for n in (7, 10, 20, 50, 100, 400, 2000):
        lo, hi = 20.0, 400.0
        for _ in range(30): c = (lo+hi)/2; lo, hi = (lo, c) if works(n, np.log1p(n*n/c)/(n-1)) else (c, hi)
        print(f"n={n}: q = 1+n^2/c works for c >= {hi:.2f}")
