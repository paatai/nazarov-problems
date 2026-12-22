"""Proposition 4.1.  E(T z) = nu E + int_{y0}^{Tz} L1 E + int_{y0}^z L2 E + f on [y0,1], E(1)=c.  Synthetic data; solution by collocation
(piecewise Chebyshev elements, graded towards y0).  (1) hypotheses satisfied; (2) each hypothesis violated in turn."""
import numpy as np
from numpy.polynomial import chebyshev as C
y0 = 0.0                                     # affine normalization: I=[0,1]
gx, gw = np.polynomial.legendre.leggauss(20)


class Mesh:
    def __init__(self, brk, p=14):
        self.brk, self.p = np.asarray(brk, float), p; self.n = (len(brk)-1)*(p+1)
        self.k = np.cos(np.pi*(np.arange(p+1)+.5)/(p+1))[::-1]; V = C.chebvander(self.k, p); self.Vi = np.linalg.inv(V)
        self.x = np.concatenate([a+(b-a)*(1+self.k)/2 for a, b in zip(brk, brk[1:])])

    def row(self, z, der=0):
        """evaluation functional (values at nodes -> value at z)"""
        e = min(max(np.searchsorted(self.brk, z, side='right')-1, 0), len(self.brk)-2); a, b = self.brk[e], self.brk[e+1]
        t = 2*(z-a)/(b-a)-1; r = np.zeros(self.n); s = slice(e*(self.p+1), (e+1)*(self.p+1))
        if der == 0: r[s] = C.chebvander(np.array([t]), self.p)[0]@self.Vi
        else: r[s] = np.array([C.chebval(t, C.chebder(np.eye(self.p+1)[j], der)) if j >= der else 0 for j in range(self.p+1)])@self.Vi*(2/(b-a))**der
        return r

    def integral(self, L, z, up):
        """row of int_0^up L(z,t) E(t) dt"""
        r = np.zeros(self.n); pts = [q for q in self.brk if q < up]+[up]
        for a, b in zip(pts, pts[1:]):
            t = a+(b-a)*(1+gx)/2; e = np.searchsorted(self.brk, .5*(a+b), side='right')-1; A, B = self.brk[e], self.brk[e+1]
            r[e*(self.p+1):(e+1)*(self.p+1)] += (gw*(b-a)/2*L(z, t))@(C.chebvander(2*(t-A)/(B-A)-1, self.p)@self.Vi)
        return r


def system(M, T, nu, L1, L2):
    return np.array([M.row(T(z))-nu(z)*M.row(z)-M.integral(L1, z, T(z))-M.integral(L2, z, z) for z in M.x])


def solve(M, A, f, c, w=None):
    """least squares with E(1)=c; the equation is divided by (1-z)"""
    W = 1/(1-M.x+1e-3); B = np.vstack([W[:, None]*A, 1e3*M.row(1.0)]); r = np.append(W*f(M.x), 1e3*c)
    E = np.linalg.lstsq(B, r, rcond=1e-14)[0]
    return E, np.max(np.abs(A@E-f(M.x)))


brk = [0]+list(.012*1.45**np.arange(12)); brk = [b for b in brk if b < .9]+[1.0]
M = Mesh(brk); print('mesh: %d elements, %d nodes' % (len(brk)-1, M.n))
g = .5
T = lambda z: z+g*z*z*(1-z); nu = lambda z: 1+.4*(1-z)
L1 = lambda z, t: .3*np.cos(2*t+z); L2 = lambda z, t: -.3*np.cos(2*t+z)+.5*(1-z)*np.sin(3*t-z)        # (A3): L1+L2 = 0 at z=1


def Q(z):
    t1 = T(z); s = 0
    for a, b, L in ((0, z, lambda t: L1(z, t)+L2(z, t)), (z, t1, lambda t: L1(z, t))):
        t = a+(b-a)*(1+gx)/2; s += np.sum(gw*(b-a)/2*np.abs(L(t))*np.sqrt(1-t))
    return (np.sqrt((1-t1)/(1-z))+s/np.sqrt(1-z))/nu(z)


zz = np.linspace(0, .9999, 400); print('(A4): max Q on [0,1) = %.4f' % max(Q(z) for z in zz))
A = system(M, T, nu, L1, L2); zero = lambda x: 0*x
sv = np.linalg.svd(A/(1-M.x+1e-3)[:, None], compute_uv=False); print('smallest singular values of the homogeneous equation:', ' '.join('%.1e' % v for v in sv[-3:]))
E, res = solve(M, A, zero, 1.0); print('(1) f=0, c=1: residual %.1e;  E at z = .02 .04 .08 .16 .32 .64 1:' % res, ' '.join('%.3e' % (M.row(z)@E) for z in (.02, .04, .08, .16, .32, .64, 1)))
print('    flatness: -z log E(z) should tend to 2 log nu(0)/T\'\'(0) = %.4f:' % (2*np.log(nu(0))/(2*g)), ' '.join('%.4f' % (-z*np.log(M.row(z)@E)) for z in (.32, .16, .08, .04, .02, .012)))
Es = lambda z: np.where(np.asarray(z) > 0, np.exp(-.3/np.maximum(z, 1e-9)), 0)*(1+np.sin(5*np.asarray(z)))      # manufactured flat solution
def manufactured(Es, T, nu, L1, L2):
    def f(x):
        out = []
        for z in np.atleast_1d(x):
            s = 0
            for up, L in ((T(z), L1), (z, L2)):
                p = [q for q in brk if q < up]+[up]
                for a, b in zip(p, p[1:]): t = a+(b-a)*(1+gx)/2; s += np.sum(gw*(b-a)/2*L(z, t)*Es(t))
            out.append(Es(T(z))-nu(z)*Es(z)-s)
        return np.array(out)
    return f
f = manufactured(Es, T, nu, L1, L2); E, res = solve(M, A, f, float(Es(1.0))); print('    manufactured flat solution recovered: max error %.1e' % np.max(np.abs(E-Es(M.x))))
print('    f not flat, f = z(1-z), c=0: residual %.1e, E(0) = %.4f, -f(0)/... E(0) must be 0: |E(0)| = %.1e, E\'(0) = %.4f, predicted f\'(0)/(1-nu(0)) = %.4f' % ((lambda s: (s[1], M.row(0.)@s[0], abs(M.row(0.)@s[0]), (M.row(0., 1)-0)@s[0]))(solve(M, A, lambda x: x*(1-x), 0.0))+(1/(1-nu(0)),)))
print('(2) hypotheses violated')
nu2 = lambda z: 1-.3*(1-z)
A2 = system(M, T, nu2, L1, L2); E, res = solve(M, A2, zero, 1.0); print('    nu(y0)=0.7<1:  f=0,c=1: residual %.1e, max|E| = %.1e near y0 (no bounded solution; the iteration gives growth)' % (res, np.max(np.abs(E))))
T3 = lambda z: z+(.35*z+.3*z*z)*(1-z); A3 = system(M, T3, nu, zero2 := (lambda z, t: 0*t), zero2); E, res = solve(M, A3, zero, 1.0)
zs = np.array([.02, .04, .08]); Ev = np.array([M.row(z)@E for z in zs]); print("    T'(y0)=1.35>1: residual %.1e, E ~ z^gamma with gamma = %.3f, %.3f; log nu(0)/log T'(0) = %.3f: only finitely smooth, not flat" % (res, *(np.diff(np.log(Ev))/np.log(2)), np.log(1.4)/np.log(1.35)))
L2b = lambda z, t: L2(z, t)+.8*t; A4 = system(M, T, nu, L1, L2b); sv = np.linalg.svd(A4, compute_uv=False)
print('    (A3) violated, (L1+L2)(1,t)=0.8t: smallest singular values %s: the kernel disappears; E(1) is no longer free' % ' '.join('%.1e' % v for v in sv[-3:]))
for amp in (2., 6., 12.):
    L2c = lambda z, t: -.3*np.cos(2*t+z)-amp*(1-z)*np.sin(3*t); A5 = system(M, T, nu, L1, L2c); sv = np.linalg.svd(A5/(1-M.x+1e-3)[:, None], compute_uv=False)
    Qm = max((lambda z: (lambda t1: (np.sqrt((1-t1)/(1-z))+sum(np.sum(gw*(b-a)/2*np.abs(L(a+(b-a)*(1+gx)/2))*np.sqrt(1-a-(b-a)*(1+gx)/2)) for a, b, L in ((0, z, lambda t: L1(z, t)+L2c(z, t)), (z, t1, lambda t: L1(z, t))))/np.sqrt(1-z))/nu(z))(T(z)))(z) for z in zz)
    print('    (A4) violated, L1+L2 = -%g(1-z) sin 3t: max Q = %.2f, smallest singular values %s' % (amp, Qm, ' '.join('%.1e' % v for v in sv[-3:])))
print('(3) no loss of derivatives in f: ratio ||E||_k/||f||_k for f = exp(-.3/z)(1-z) sin(Nz), c=0 (example (1))')
brk2 = [0]+list(.012*1.3**np.arange(18)); brk2 = [b for b in brk2 if b < .95]+[1.0]; brk = brk2; M2 = Mesh(brk2, 16); A = system(M2, T, nu, L1, L2)
Dm = [np.eye(M2.n)]+[np.array([M2.row(z, k) for z in M2.x]) for k in (1, 2, 3)]
for N in (4, 8, 16, 32):
    f = lambda x: np.exp(-.3/np.maximum(x, 1e-9))*(1-x)*np.sin(N*x); E, res = solve(M2, A, f, 0.0); F = f(M2.x)
    print('    N=%2d residual %.0e  k=0..3:' % (N, res), ' '.join('%.2f' % (max(np.abs(Dm[j]@E).max() for j in range(k+1))/max(np.abs(Dm[j]@F).max() for j in range(k+1))) for k in range(4)))
print('(4) without (A4) uniqueness can fail: second smallest singular value for L1+L2 = amp (1-z) g(t)')
for name, gg in (('sin 3t', lambda t: np.sin(3*t)), ('1', lambda t: 1+0*t)):
    out = []
    for amp in (-60, -40, -25, -15, -8, -4, 0, 4, 8, 15, 25, 40, 60):
        L2c = lambda z, t: -L1(z, t)+amp*(1-z)*gg(t); A5 = system(M, T, nu, L1, L2c) if False else None
        out.append(amp)
    import itertools
    brk = [0]+list(.012*1.45**np.arange(12)); brk = [b for b in brk if b < .9]+[1.0]
    B0 = system(M, T, nu, L1, lambda z, t: -L1(z, t)); B1 = np.array([M.integral(lambda z, t: (1-z)*gg(t), z, z) for z in M.x]); W = 1/(1-M.x+1e-3)[:, None]
    s = np.array([np.linalg.svd(W*(B0-a*B1), compute_uv=False)[-2] for a in np.linspace(-60, 60, 121)]); i = np.argmin(s)
    from scipy.optimize import minimize_scalar
    r = minimize_scalar(lambda a: np.linalg.svd(W*(B0-a*B1), compute_uv=False)[-2], bounds=(np.linspace(-60, 60, 121)[i]-1, np.linspace(-60, 60, 121)[i]+1), method='bounded', options={'xatol': 1e-9})
    print('    g=%s: second smallest singular value has minimum %.1e at amp=%.4f (0 there means a two-dimensional kernel)' % (name, r.fun, r.x))
