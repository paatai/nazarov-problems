# Curated by Paata Ivanisvili
# Hostile audit A, target nodal-variance-lower: a sharp test of the identity E[F Z]=E F(f_n+w) used in Theorem 1.
# For zonal w=Z_s one has <u,g Z_s>=s u(ge), so Z(u)=exp(-s^2/2) * mean over the sphere of exp(s u(x)): no sampling of SO(3).
# (a) n=2, F=tau^2 (tau^2 = 6 (tr M^3)^2/(tr M^2)^3);  (b) n=6 and n=10, F=N (number of nodal components).
# Also: Var Z = int e^{<w,gw>}dg - 1 and the part of Z of order >= 4 has the variance Theta_n(s) (projection by regression on |u|^2,
# which is the only invariant of order 2).
import numpy as np
from math import pi, sqrt
rng = np.random.default_rng(77)
src = open('check_thm1.py').read(); i = src.index('SRC = r'); j = src.index("print('Part B.")
ns = {}; exec("import numpy as np, ctypes, tempfile, subprocess\nfrom scipy.special import lpmv, gammaln\nfrom math import pi, sqrt\nrng=np.random.default_rng(1)\n"+src[i:j], ns)
lib, theta, lpmv, gammaln = ns['lib'], ns['theta'], ns['lpmv'], ns['gammaln']

def basis(n, x, ph):
    """values of the orthonormal basis (n=degree) at the nodes: columns m=0, cos m, sin m"""
    c = [lpmv(m, n, x)*np.exp(.5*(gammaln(n-m+1)-gammaln(n+m+1)))*(1 if m == 0 else sqrt(2)) for m in range(n+1)]
    return np.stack([c[0]]+[c[m]*np.cos(m*ph) for m in range(1, n+1)]+[c[m]*np.sin(m*ph) for m in range(1, n+1)], axis=-1)

# (a)
n = 2; gx, gw = np.polynomial.legendre.leggauss(16); ph = np.arange(32)*2*pi/32
Xg, Pg = np.meshgrid(gx, ph, indexing='ij'); W = (gw[:, None]*np.ones(32)/64).ravel()
Bq = basis(n, Xg.ravel(), Pg.ravel())
def inv(xi):
    """tau^2 from the moments of u over the sphere: for u=x^T M x, mean u^2=(2/15)tr M^2, mean u^3=(8/105)tr M^3"""
    u = xi@Bq.T; m2 = (u*u)@W; m3 = (u**3)@W
    return 6*(105/8*m3)**2/(15/2*m2)**3, u
for s in (1.5, 2.5):
    A = []
    for b in range(40):
        xi = rng.normal(size=(20000, 5)); F0, u = inv(xi); Z = np.exp(s*u-s*s/2)@W
        x2 = xi.copy(); x2[:, 0] += s; F1, _ = inv(x2)
        R = (xi**2).sum(1)-5
        A.append([(F0*(Z-1)).mean(), (F1-F0).mean(), Z.var(), (Z*R).mean()**2/10, F0.mean()])
    A = np.array(A); m = A.mean(0); e = A.std(0)/sqrt(40)
    x, w = np.polynomial.legendre.leggauss(64); P = np.polynomial.legendre.legval(x, [0, 0, 1]); tot = .5*(w*np.exp(s*s*P)).sum()-1
    odd = .5*(w*(np.sinh(s*s*P))).sum()
    print('(a) n=2 s=%.1f: E[F(Z-1)]=%.4f(%.4f), E F(f+w)-E F(f)=%.4f(%.4f); Var Z=%.3f(%.3f) formula %.3f; order-2 part %.3f(%.3f) formula %.3f; rest (even, >=4) formula %.3f, odd %.3f'
          % (s, m[0], e[0], m[1], e[1], m[2], e[2], tot, m[3], e[3], s**4/10, theta(2, s), odd))
# (b)
for n, K, s in ((6, 12000, 1.5), (10, 8000, 1.5)):
    ppw = 24; nt = ppw*n//2+1; nf = ppw*n; th = np.linspace(0, pi, nt)
    C = np.array([lpmv(m, n, np.cos(th))*np.exp(.5*(gammaln(n-m+1)-gammaln(n+m+1)))*(1 if m == 0 else sqrt(2)) for m in range(n+1)]).T
    wt = np.sin(th)*pi/(nt-1)/2/nf; p = np.empty(nt*nf, np.int32); D = np.zeros((K, 3))
    for k in range(K):
        a = rng.normal(size=n+1); b = rng.normal(size=n+1)
        for q in (0, 1):
            c = (a-1j*b)/2; c[0] = a[0]+q*s
            X = np.zeros((nt, nf//2+1), complex); X[:, :n+1] = C*c; v = np.ascontiguousarray(np.fft.irfft(X, nf, axis=1)*nf)
            D[k, q] = lib.domains(v.ctypes.data, nt, nf, p.ctypes.data)-1
            if q == 0: D[k, 2] = (np.exp(s*v-s*s/2).sum(1)*wt).sum()
    N0, N1, Z = D.T; c1 = (N0-N0.mean())*(Z-Z.mean()); d = N1-N0
    print('(b) n=%d s=%.1f K=%d: Cov(N,Z)=%.4f(%.4f), D_n(s)=%.4f(%.4f); mean Z=%.4f' % (n, s, K, c1.mean(), c1.std()/sqrt(K), d.mean(), d.std()/sqrt(K), Z.mean()))
