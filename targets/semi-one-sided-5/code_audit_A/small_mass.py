# Curated by Paata Ivanisvili
"""Third-order expansion for small mass (own derivation): with c_q = Fourier coefficients of mubar (mass 1),
cost_{M mubar}(K)^2 = 1 + 4 M^2 sum_{k in K} |c_k|^2 + 8 M^3 T + O(M^4),   T = sum_{j in K} sum_{0<q<j} Re(conj(c_j) c_q c_{j-q}) (1_K(q) + 1_K(j-q) - 1),
D(M,n)^2 = 1 + 4 n M^2 + 4 n (n-1) M^3 + O(M^4).  Check of both, by Richardson extrapolation."""
import numpy as np
from structure_checks_lib import lsq, E
rng = np.random.default_rng(8); w1 = 0
for _ in range(200):
    J = rng.integers(1, 6); w = rng.exponential(size=J); w /= w.sum(); th = rng.uniform(0, 2*np.pi, J); K = sorted(rng.choice(np.arange(1, 10), rng.integers(1, 5), replace=False).tolist()); m = max(K)
    c = np.array([(w*np.exp(-1j*q*th)).sum() for q in range(m+1)]); T = sum((np.conj(c[j])*c[q]*c[j-q]).real*((q in K)+(j-q in K)-1) for j in K for q in range(1, j)); s = 4*sum(abs(c[k])**2 for k in K)
    f = lambda M: ((abs(lsq([(M*a, t) for a, t in zip(w, th)], K)[0])**2).sum()-1-s*M*M)/M**3; h = 1e-3; w1 = max(w1, abs(2*f(h/2)-f(h)-8*T)/(1+abs(8*T)))
print('largest relative error of the coefficient 8 T: %.1e' % w1)
for n in (1, 2, 5, 9): h = 1e-3; g = lambda M: ((E(n, M)**2).sum()-1-4*n*M*M)/M**3; print('n = %d: coefficient of M^3 in D^2: %.4f, expected %d' % (n, 2*g(h/2)-g(h), 4*n*(n-1)))
