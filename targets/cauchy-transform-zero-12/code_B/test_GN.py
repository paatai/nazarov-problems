# Curated by Paata Ivanisvili
# X = unit disc, x_0 = 0, one more end at r.  AA = {g(0)=0}, |g|^2 = pi sum k|g_k|^2, S_n = z^-n, K_n = z^n.
# ratio(N,b,t,A,D,r) = largest generalized eigenvalue of (left side)^2 against |K_J|^2; (G_N) holds iff it is <= 1.
import numpy as np
from mpmath import mp, mpf, ellipk, ellipe
from math import comb
_G = {}
def gram(N, r):                                                    # Gram matrix / pi of the functionals a_k, [.]_{1,i}
    if (N, r) in _G: return _G[(N, r)]
    G = np.zeros((N+3, N+3))
    for k in range(1, N+1):
        G[k-1, k-1] = 1/k
        for i in range(3): G[k-1, N+i] = G[N+i, k-1] = comb(k, i)*r**(k-i)/k if k >= i else 0
    ks = np.arange(1, 4000)
    v = np.array([[1.0]*len(ks), ks/1.0, ks*(ks-1)/2.0])
    for i in range(3):
        for j in range(3): G[N+i, N+j] = np.sum(v[i]*v[j]*r**(2.0*ks-i-j)/ks)
    _G[(N, r)] = G
    return G
def ratio(N, b, t, A, D, r):
    L = 3*N+3
    q = np.zeros(L+1, complex); q[0] = 1
    for k in range(1, min(len(b), L-1)+1): q[k+1] = b[k-1]          # z f = sum q_k z^k
    M = np.zeros((N+3, N), complex); S = np.zeros((N, N), complex)
    p = np.zeros(L+1, complex); p[0] = 1
    for d in range(1, N+1):
        p = np.convolve(p, q)[:L+1]                                  # z^d f^d
        s = [p[d-n] if d-n >= 0 else 0 for n in range(0, N+1)]
        S[:, d-1] = s[1:]
        for k in range(1, N+1): M[k-1, d-1] = p[d+k]                 # a_k
        J = [t**d, d*t**(d-1)*A, d*t**(d-1)*D+d*(d-1)/2*t**(d-2)*A**2 if d > 1 else D]
        for i in range(3):
            SJ = sum(s[n]*(-1)**i*comb(n+i-1, i)*r**(-n-i) for n in range(1, N+1))
            M[N+i, d-1] = J[i]-(s[0] if i == 0 else 0)-SJ
    G = gram(N, r)
    H = M.conj().T @ np.linalg.solve(G, M); Q = S.conj().T @ np.diag(np.arange(1, N+1)) @ S
    w = np.linalg.eigvals(np.linalg.solve(Q, H)); return max(w.real)
if __name__ == '__main__':
    r = 0.5
    for name, b1 in (('1/z+z', 1.0), ('1/z+0.6z', 0.6), ('1/z-z', -1.0), ('1/z+1.05z', 1.05), ('1/z+1.3z', 1.3)):
        t, A, D = 1/r+b1*r, -1/r**2+b1, 1/r**3
        print(name, 'c = %.4f' % (D/A), [round(ratio(N, [b1], t, A, D, r), 5) for N in (1, 2, 3, 4, 6)])
    k = 0.8                                                           # f = 1/z + a z^2 : univalent iff |a| <= 1/2
    for a in (0.5, 0.55, 0.7):
        t, A, D = 1/r+a*r**2, -1/r**2+2*a*r, 1/r**3+a
        print('1/z+%.2fz^2' % a, 'c = %.4f' % (D/A), [round(ratio(N, [0, a], t, A, D, r), 5) for N in (1, 2, 3, 4, 6)])
