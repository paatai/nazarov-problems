# Curated by Paata Ivanisvili
# Blind reconstruction A (N134, semi-one-sided-5): basic routines. Numerical evidence only.
import numpy as np
def muhat(th, w, m):                     # \hat mu(q), q = 0..m, for atoms exp(i th_j) with weights w_j
    q = np.arange(m+1); return (np.exp(-1j*np.outer(q, th))*w).sum(1)
def expser(a, sign):                     # coefficients 0..m of exp(sign*2*sum_{q>=1} a_q z^q)
    m = len(a)-1; c = np.zeros(m+1, complex); c[0] = 1; q = np.arange(m+1)
    for j in range(1, m+1): c[j] = sign*2*np.sum(q[1:j+1]*a[1:j+1]*c[j-1::-1][:j])/j
    return c
def Tmat(d):
    m = len(d); T = np.zeros((m, m), complex)
    for j in range(m): T[j, :j+1] = d[j::-1]
    return T
def solve(d, K):                         # minimizer v (degree max K) and cost^2: solution of A w = -a of least norm, by QR
    K = sorted(K); m = K[-1]; T = Tmat(d[:m+1])[K, :]; A = T[:, 1:]; a = T[:, 0]
    Q, R = np.linalg.qr(A.conj().T); w = -Q@np.linalg.solve(R.conj().T, a)
    v = np.concatenate([[1.0+0j], w]); return v, float(np.vdot(v, v).real)
def E(M, n):                             # E_q(M), q = 0..n
    a = np.full(n+1, float(M)); return expser(a, 1).real
def D2(M, n): return float(np.sum(E(M, n)**2))
def Psi(n, x):                           # Psi_n(x), x >= 1
    if x <= 1: return 1.0
    lo, hi = 0.0, 1.0
    while D2(hi, n) < x: hi *= 2
    for _ in range(80):
        mid = (lo+hi)/2
        if D2(mid, n) < x: lo = mid
        else: hi = mid
    return float(np.sum(E((lo+hi)/2, n))**2)
def val(v, th): return np.exp(1j*np.outer(th, np.arange(len(v))))@v
