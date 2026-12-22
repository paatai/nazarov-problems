"""Curated by Paata Ivanisvili.  Evidence only.
Part 1: size of the lower-bound event of Section 6: f + xi, xi with covariance b P_rho, band |latitude| < rho, b = A^2/rho.
Nodal lines are counted on a latitude-longitude grid of the sphere (N = number of nodal domains - 1).
Part 2: Theorem 4 in the second-order regime, independent modes with variances 1 + s g_l(m/n), g_l a Legendre polynomial with mean zero over the modes, both signs of s."""
import numpy as np, time
from scipy.special import gammaln
from scipy import ndimage
rng = np.random.default_rng(11)
def legendre(n, t):                                                       # L^2(normalised)-orthonormal associated Legendre functions of degree n, all m >= 0
    x = np.cos(t); s = np.sin(t); out = np.empty((n+1, len(t)))
    ls = np.log(np.maximum(s, 1e-300))
    for m in range(n+1):
        lp = .5*(np.log(2*m+1.)+gammaln(2*m+1)-2*m*np.log(2)-2*gammaln(m+1))+m*ls   # normalised P_m^m, squared mean 1 with the factor for m handled below
        a = np.exp(np.maximum(lp, -700)); p0 = np.where(lp < -700, 0, a); p1 = np.sqrt(2*m+3.)*x*p0
        if n == m: out[m] = p0; continue
        for l in range(m+2, n+1):
            c = np.sqrt((4*l*l-1.)/(l*l-m*m)); d = np.sqrt(((l-1.)**2-m*m)/(4*(l-1.)**2-1)); p0, p1 = p1, c*(x*p1-d*p0)
        out[m] = p1
    return out
class Sph:
    def __init__(s, n, k=16):                                                # k grid points per wavelength 2 pi / n; k = 7 is too coarse: it gives a spurious first-order effect of about 10^(-3)
        s.n = n; s.nt = int(k*n/2)+1; s.np = 2*int(k*n/2); s.t = np.pi*(np.arange(s.nt)+.5)/s.nt; s.P = legendre(n, s.t)/np.sqrt(2*n+1)
    def field(s, var):                                                      # var[m]: variance factor of the modes +-m;  E f^2 = 1 if var = 1
        n = s.n; g = (rng.standard_normal(n+1)+1j*rng.standard_normal(n+1))*np.sqrt(var/2); g[0] = rng.standard_normal()*np.sqrt(var[0]); C = np.zeros((s.nt, s.np//2+1), complex)
        C[:, :n+1] = (s.P*np.where(np.arange(n+1) == 0, 1, np.sqrt(2)/np.sqrt(1)*1.0)[:, None]*g[:, None]).T*np.where(np.arange(n+1) == 0, 1, .5*np.sqrt(2)*np.sqrt(1))[None, :]*s.np
        return np.fft.irfft(C, s.np, axis=1)
    def N(s, u):
        tot = 0
        for sg in (u > 0, u <= 0):
            lab, k = ndimage.label(sg); par = list(range(k+1))
            def f(a):
                while par[a] != a: par[a] = par[par[a]]; a = par[a]
                return a
            for r in range(s.nt):
                a, b = lab[r, 0], lab[r, -1]
                if a and b: par[f(a)] = f(b)
            for r in (0, s.nt-1):                                             # the poles: join a row of constant sign only (n large: one value near the pole)
                a = [v for v in np.unique(lab[r]) if v]
                if len(np.unique(sg[r])) == 1:
                    for v in a[1:]: par[f(v)] = f(a[0])
            tot += len({f(v) for v in range(1, k+1)})
        return tot-1
print("Part 1")
for n, reps in ((60, 60), (120, 40)):
    S = Sph(n); m = np.arange(n+1); chk = np.mean([(S.field(np.ones(n+1))**2*np.sin(S.t)[:, None]).sum()/np.sin(S.t).sum()/S.np for _ in range(20)])
    N0 = np.array([S.N(S.field(np.ones(n+1))) for _ in range(reps)]); a = N0.mean()/n**2
    print("n=%d: mean of f^2 %.3f (should be 1), mean of N/n^2 = %.4f +- %.4f" % (n, chk, a, N0.std()/np.sqrt(reps)/n**2))
    for A2 in (4., 16.):
        for rho in (.15, .3, .6):
            b = A2/rho; hi = m >= n*np.cos(rho); D1 = 2*hi.sum(); ent = D1/2*(b-np.log(1+b)); N1 = np.array([S.N(S.field(1+b*hi)) for _ in range(reps)]); eps = (N0.mean()-N1.mean())/n**2
            print("   A^2=%4.0f rho=%.2f dim=%3d: decrease of the mean eps=%.4f +- %.4f (eps/(a sin rho)=%.2f), relative entropy %.1f = %.2f rho n A^2 = %5.0f eps n" % (A2, rho, D1, eps, np.hypot(N0.std(), N1.std())/np.sqrt(reps)/n**2, eps/(a*np.sin(rho)), ent, ent/(rho*n*A2), ent/(eps*n)))

print("Part 2")
from numpy.polynomial import legendre as Lg
n, reps = 100, 300; S = Sph(n); m = np.arange(n+1); w = np.where(m == 0, 1, 2)
def run(v, r): x = np.array([S.N(S.field(v)) for _ in range(r)]); return x.mean()/n**2, x.std()/np.sqrt(r)/n**2, x.std()
a, ea, sd = run(np.ones(n+1), 3*reps); print("n=%d: mean of N/n^2 = %.5f +- %.5f, standard deviation of N = %.1f" % (n, a, ea, sd))
for l in (2, 4, 6):
    for s in (.45, .9, -.45, -.9):
        g = Lg.legval(m/n, [0]*l+[1]); g = g-(w*g).sum()/w.sum(); g = g/abs(g).max(); v = 1+s*g; eta = (w*(v-1-np.log(v))).sum()/2/(2*n+1); c, e, _ = run(v, reps)
        print("  l=%d s=%+.2f: relative entropy eta (2n+1) with eta=%.4f, change of the mean of N/n^2 = %+.5f +- %.5f, divided by eta: %+.3f +- %.3f" % (l, s, eta, c-a, np.hypot(e, ea), (c-a)/eta, np.hypot(e, ea)/eta))
