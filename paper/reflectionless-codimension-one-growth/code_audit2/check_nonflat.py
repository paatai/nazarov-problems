# Curated by Paata Ivanisvili
# Independent test of (9.1) and (4.5) of the paper for u = |x1^2-x2^2| in R^3 (div T = 0, Delta u = 2|grad V| H^2 on {V=0}), z and e arbitrary.
import numpy as np
rng = np.random.default_rng(1)
def u(x): return np.abs(x[..., 0]**2-x[..., 1]**2)
def F(x): s = np.sign(x[..., 0]**2-x[..., 1]**2); return np.stack([2*x[..., 0]*s, -2*x[..., 1]*s, 0*s], -1)
nt, nf, nr = 400, 1600, 120
ct, wt = np.polynomial.legendre.leggauss(nt); ph = (np.arange(nf)+.5)*2*np.pi/nf
st = np.sqrt(1-ct**2); N = np.stack([st[:, None]*np.cos(ph), st[:, None]*np.sin(ph), ct[:, None]*np.ones(nf)], -1); WS = wt[:, None]*np.ones(nf)*2*np.pi/nf
rr, wr = np.polynomial.legendre.leggauss(nr); rr = (rr+1)/2; wr = wr/2
for z, e, R in ((np.array([.3, .1, -.2]), np.array([.6, .48, .64]), 1.), (np.array([.4, .4, .1]), np.array([0., .8, .6]), .7), (np.zeros(3), np.array([1., 1., 0.])/2**.5, 1.3)):
    uz = u(z)
    I = Dp = A = B = 0.; b = .7
    for r, w in zip(rr, wr):
        x = z+R*r*N; f = F(x); fe = f @ e; f2 = (f**2).sum(-1); I += w*R**3*r*r*(WS*f2).sum(); Dp += w*R**3*r*r*(WS*(f2-fe**2)).sum()
        chi = (1-r*r)**3; gc = -6*(1-r*r)**2*r/R*N          # chi and grad chi
        hh = R*r*(N @ e); X = R*r*N+hh[..., None]*e           # y+k h e with k = 2
        TT = (f*gc).sum(-1)*(f*X).sum(-1)-.5*f2*(gc*X).sum(-1); T0 = b*b*((gc @ e)*(X @ e)-.5*(gc*X).sum(-1))
        A += w*R**3*r*r*(WS*chi*(f2-fe**2)).sum(); B += w*R**3*r*r*(WS*(TT-T0)).sum()
    # M = int_B (u-u(z)) d(Delta u): planes x1 = +-x2, density 2|grad V| = 4 sqrt(x1^2+x2^2) = 4|a|, a = signed arclength in the (x1,x2)-plane
    M = 0.
    for sg in (1, -1):
        d = np.array([1, sg, 0])/2**.5; n = np.array([1, -sg, 0])/2**.5; p = z @ n; q = R*R-p*p
        if q > 0:
            a0 = z @ d; t, wq = np.polynomial.legendre.leggauss(600); L = q**.5; a = a0+L*t; h = np.sqrt(np.maximum(q-(a-a0)**2, 0)); M += np.sum(wq*L*4*np.abs(a)*2*h)*(-uz)
    x = z+R*N; f = F(x); fe = f @ e; ut = u(x)-uz; h = R*(N @ e); psi = ut-h*fe; fp = f-fe[..., None]*e; S = lambda g: R*R*(WS*g).sum()
    W = I/R**3-S(ut**2)/R**4
    lhs = 2*Dp+2*M+R**3*W+S(psi**2)/R; rhs = S(R*(N @ e)**2*(fp**2).sum(-1)+2*psi*(fp*N).sum(-1))
    print("z=%s e=%s R=%.1f: M=%.4f  (9.1) left %.5f right %.5f | (4.5) left %.6f right %.6f" % (z, np.round(e, 2), R, M, lhs, rhs, A, B))
