# Curated by Paata Ivanisvili
# Hostile audit A, target nodal-variance-lower: independent Monte Carlo for the numbers quoted in 5.2 of constructor_A.md
# (n=20): D_n(3), D_n(3.5), D_n(4), and the coefficient (1/24) Cov(N, (1/4pi) int H_4(f_n)).  Different code (domain count with a
# saddle rule on the whole sphere, poles included).  Evidence only.
import numpy as np, sys, os, io, contextlib
from math import pi, sqrt
src = open('check_thm1.py').read()
i = src.index('SRC = r'); j = src.index("print('Part B.")
ns = {'__name__': 'lib'}
exec("import numpy as np, ctypes, tempfile, subprocess\nfrom scipy.special import lpmv, gammaln\nfrom math import pi, sqrt\nrng=np.random.default_rng(2026)\n"+src[i:j], ns)
lib, theta, lpmv, gammaln, rng = ns['lib'], ns['theta'], ns['lpmv'], ns['gammaln'], ns['rng']
n = 20; K = int(sys.argv[1]); S = (3., 3.5, 4.); ppw = 20
nt = ppw*n//2+1; nf = ppw*n; th = np.linspace(0, pi, nt)
C = np.array([lpmv(m, n, np.cos(th))*np.exp(.5*(gammaln(n-m+1)-gammaln(n+m+1)))*(1 if m == 0 else sqrt(2)) for m in range(n+1)]).T
w = np.sin(th)*pi/(nt-1)/2/nf                                       # (1/4pi) int dsigma (trapezoidal rule; error O(h^2))
p = np.empty(nt*nf, np.int32); R = np.zeros((K, 4)); H = np.zeros(K)
for k in range(K):
    a = rng.normal(size=n+1); b = rng.normal(size=n+1)
    for q, s in enumerate((0,)+S):
        c = (a-1j*b)/2; c[0] = a[0]+s
        X = np.zeros((nt, nf//2+1), complex); X[:, :n+1] = C*c
        v = np.ascontiguousarray(np.fft.irfft(X, nf, axis=1)*nf)
        R[k, q] = lib.domains(v.ctypes.data, nt, nf, p.ctypes.data)-1
        if q == 0: v2 = v*v; H[k] = ((v2*v2-6*v2+3).sum(1)*w).sum()
N = R[:, 0]
print('n=20, samples', K, ': E N = %.3f, Var N/n^2 = %.4f' % (N.mean(), N.var()/n**2))
for q, s in enumerate(S):
    d = R[:, q+1]-N; print('  D_n(%.1f) = %.3f +- %.3f ; D^2/Theta_n = %.2e' % (s, d.mean(), d.std()/sqrt(K), d.mean()**2/theta(n, s)))
cv = (N-N.mean())*(H-H.mean()); print('  (1/24)Cov(N,(1/4pi)int H_4) = %.5f +- %.5f' % (cv.mean()/24, cv.std()/sqrt(K)/24))
