"""Theorem 2 (d=3): the zero divisor b.  Own derivation of the scalar equation, solution by collocation in a graded variable (not by the
Volterra equation of the paper), and a test of B(a,b)(u)=0 from the definition: tangential derivatives of a(<.,e>), b(<.,e>) on great circles."""
import numpy as np
from numpy.polynomial import polynomial as P, chebyshev as C
from scipy.special import roots_jacobi, gamma
cj = [1.0]
for i in range(6): cj.append(cj[-1]*(2*i+1)/(2*i+2))
dl = [0, -.8, 2.6, -2.8, 1.0]
be = np.array([0]+[dl[j]/(1-cj[j]) for j in range(1, 5)]); bb = np.array([0]+[dl[j]*cj[j]/(1-cj[j]) for j in range(1, 5)])
y0 = .5; w0 = y0*y0
beta = lambda t: P.polyval(t/w0, be); bbar = lambda r: P.polyval(r/w0, bb)
# condition: int_{w0}^r (beta(t)-bbar(r)) psi'(t) (r-t)^(-1/2) dt = 0, w0<r<=1.  Unknown Lam = I^(1/2) psi (base point w0), psi = I^(-1/2) Lam.
# near w0: Lam ~ exp(-k/(r-w0)), k = gamma(w0)/(delta''(w0)/2), gamma = beta'/2, delta = beta-bbar
g0 = .5*P.polyval(1.0, P.polyder(be))/w0; dd = .5*P.polyval(1.0, P.polyder(P.polysub(be, bb), 2))/w0**2; k = g0/dd
print('gamma(w0) = %.6f = sigma_3/(2 w0) = %.6f;  exponent k = %.5f (Lam ~ exp(-k/(r-w0)))' % (g0, 184/25575/2/w0, k))
J, s0 = 40, k/4/(1-w0); a = 2/np.log((1+s0)/s0); kap = .5*k/(1-w0)
r_of = lambda xi: w0+(1-w0)*s0*np.expm1((xi+1)/a); xi_of = lambda r: a*np.log1p((r-w0)/(1-w0)/s0)-1; jac = lambda xi: (1-w0)*s0*np.exp((xi+1)/a)/a


def fder(r, order):
    """derivatives (0,1,2) in r of phi(s) T_j(xi(s))"""
    s = (r-w0)/(1-w0); u = 1/s; ph = np.exp(-kap*(u-1)); p1 = kap*u*u; p2 = p1*p1-2*kap*u**3; b = a/(s+s0); b1 = -b*b/a
    E = np.eye(J); xi = xi_of(r); T = [C.chebval(xi, C.chebder(E, q, axis=0) if q else E).T for q in range(3)]
    f = [T[0], T[1]*b[:, None], T[2]*(b*b)[:, None]+T[1]*b1[:, None]]
    out = [f[0], f[1]+p1[:, None]*f[0], f[2]+2*p1[:, None]*f[1]+p2[:, None]*f[0]][order]
    return ph[:, None]*out/(1-w0)**order


tj, wj = roots_jacobi(80, -.5, 0)


def half(r, order):
    """I^(1/2) of the derivative of the given order, at the points r (graded Gauss-Jacobi)"""
    out = []
    for rr in np.atleast_1d(r):
        xr = float(xi_of(rr)); x1 = -1+(xr+1)*(1+tj)/2; r1 = r_of(x1); h = (rr-r1)/(xr-x1)
        out.append(((xr+1)/2)**.5/gamma(.5)*((wj*h**-.5*jac(x1))@fder(r1, order)))
    return np.array(out)


# psi = D^(1/2) Lam = I^(1/2) Lam', psi' = I^(1/2) Lam''
nx = 90; x = -np.cos(np.pi*(np.arange(nx)+.5)/nx); R = r_of(-1+2*(.1+.9*(x+1)/2)); A = np.zeros((nx, J))
for i, rr in enumerate(R):
    xr = float(xi_of(rr)); x1 = -1+(xr+1)*(1+tj)/2; r1 = r_of(x1); h = (rr-r1)/(xr-x1)
    A[i] = ((xr+1)/2)**.5*((wj*h**-.5*jac(x1)*(beta(r1)-bbar(rr)))@half(r1, 1+1))
W = 1/(np.exp(-kap*((1-w0)/(R-w0)-1))+1e-3)
sv = np.linalg.svd(W[:, None]*A, compute_uv=False); print('singular values of the collocation matrix:', ' '.join('%.1e' % v for v in sv[:2]), '...', ' '.join('%.1e' % v for v in sv[-4:]))
for J1 in (16, 24, 32, 40):
    e = np.ones(J1); Q = np.linalg.svd(e[None, :])[2][1:].T; c = np.zeros(J)
    M_ = np.vstack([W[:, None]*(A[:, :J1]@Q), 1e-9*Q]); c[:J1] = e/J1+Q@np.linalg.lstsq(M_, np.concatenate([-W*(A[:, :J1]@e/J1), -1e-9*e/J1]), rcond=None)[0]
    print('  J=%d: Lam(1)=1, max residual %.2e' % (J1, np.abs(A@c).max()))
# b(y) = sign(y) psi(y^2);  b'(y) = 2|y| psi'(y^2)
ap = lambda y: beta(y*y)
y = np.linspace(.5, 1, 11); print('y ', ' '.join('%8.3f' % v for v in y)); print("b'", ' '.join('%8.2e' % v for v in 2*y[1:]*(half(y[1:]**2, 2)@c)))
bmax = np.max(np.abs(2*np.sqrt(R)*(half(R, 2)@c)))


ng = 260; kk = np.arange(ng); xg = np.cos(np.pi*(kk+.5)/ng)[::-1]; bw = ((-1.0)**kk*np.sin(np.pi*(kk+.5)/ng))[::-1]
tabl = 2*np.sqrt(r_of(xg))*(half(r_of(xg), 2)@c)              # b' on a graded grid


def bp(y):
    y = np.abs(y); out = np.zeros(len(y)); i = np.where(y > y0+1e-7)[0]
    for ch in np.array_split(i, max(1, len(i)//2000)):
        if len(ch) == 0: continue
        D = xi_of(y[ch]**2)[:, None]-xg[None, :]; D[np.abs(D) < 1e-15] = 1e-15; Wb = bw/D
        out[ch] = (Wb@tabl)/Wb.sum(1)
    return out


print('B(a,b)(u) from the definition: C_u = {rho (cos al) ...}, d_u a = s a\'(rho cos al), trapezoidal rule in al; max|b\'| = %.2e' % bmax)
print('   s=<u,e>   B(a,b)(u)      int |d_u a||d_u b|')
print('   (N = number of points on the circle)')
for s in (.05, .2, .35, .5, .6, .7, .78, .83, .86, .9):
    rho = np.sqrt(1-s*s); v = []
    for N in (4000, 40000):                                  # by symmetry the points with cos>0, sin>0 suffice (a', b' are even)
        al = 2*np.pi*(np.arange(N//4)+.5)/N; y = rho*np.cos(al); da, db = s*ap(y), s*bp(y); w = 8*np.pi/N
        v.append(w*np.sum(da*db)-w*np.sum(da)*w*np.sum(db)/(2*np.pi))
    print('   %.2f   N=4000: %+.2e   N=40000: %+.2e    %.3e' % (s, v[0], v[1], w*np.sum(np.abs(da*db))))
# the same for a direction-dependent check of the reduction: 3D vectors, finite differences of the 0-homogeneous extension
rng = np.random.default_rng(0); print('d_u a from 3D finite differences against s a\'(y): ', end='')
aint = P.polyint(np.insert(np.zeros(2*len(be)-2), 0, 0)); co = np.zeros(2*len(be)-1); co[::2] = be/w0**np.arange(len(be)); ai = P.polyint(co)
err = 0
for _ in range(50):
    u = rng.standard_normal(3); u /= np.linalg.norm(u); v = rng.standard_normal(3); v -= v@u*u; v /= np.linalg.norm(v); h = 1e-5
    f = lambda t: P.polyval((v+t*u)[2]/np.linalg.norm(v+t*u), ai); err = max(err, abs((f(h)-f(-h))/(2*h)-u[2]*ap(np.array([v[2]]))[0]))
print('%.1e' % err)
