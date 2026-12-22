# Curated by Paata Ivanisvili
# A numerical check of Sections 8 and 9 (not used in the proofs).
# Bodies: half-length c, side rho*(1+c^-2 q(z/rho)) = 1 with q'' = psi_w, psi_w(v) = ((1-w)+w v^2) exp(-v^2), followed by the exact spherical end of Section 8.2.
# Method A: the 2x2 determinant of alpha -> (D_0 alpha, D_1 alpha) of (9.7), from a product integration method for the Volterra equation.
# Method B: the mode-4 block of the weighted Funk transform, divided by the Funk transform, in spherical harmonics of degree <= L; no condition at the pole is used.
# Both should be singular at the same w.  Usage: python3 long_body_check.py
import numpy as np, time
from scipy.special import erf, lpmv, gammaln, eval_legendre
from scipy.optimize import brentq
t0 = time.time(); T4 = lambda x: 8*x**4 - 8*x**2 + 1
GL = lambda n: np.polynomial.legendre.leggauss(n)

def profile(c, w):
    """G, G', G'' as functions of v >= 0; also v_c and b = sqrt((c/r_c)^2-1)."""
    E = lambda x: np.exp(-x*x); sp = np.sqrt(np.pi); e = c**-2
    qa = lambda x: x*sp/2*erf(x) - (1 - E(x))/2; qa1 = lambda x: sp/2*erf(x)
    qb1 = lambda x: -x/2*E(x) + sp/4*erf(x); qb = lambda x: x*qb1(x) - .5*(1 - (1 + x*x)*E(x))
    g = lambda x: 1 + e*((1-w)*qa(x) + w*qb(x)); g1 = lambda x: e*((1-w)*qa1(x) + w*qb1(x)); g2 = lambda x: e*((1-w) + w*x*x)*E(x)
    th = g1(c); nu = g(c) - c*th; n = np.hypot(nu, th); R = (1 - th*c)/n; vc = (c + R*th/n)/(R*nu/n); K = c*c - R*R
    def G(v):
        v = np.asarray(v, float); q = np.sqrt(np.maximum(R*R*v*v - K, 1e-30)); m = v > vc
        return np.where(m, (c*v - q)/K, g(v)), np.where(m, (c - R*R*v/q)/K, g1(v)), np.where(m, R*R/q**3, g2(v))
    return G, vc, np.sqrt((c/R)**2 - 1)

def k(G, r, v):
    g, g1, g2 = G(v); N = g - v*g1; return (N + r*g2)/(g*g + r*(N*N + g1*g1))**1.5

def series(a0, a2, m=40):                         # power series of the solutions on the cylinder, used as starting values
    be = lambda i, j: 0.5*np.exp(gammaln(i + .5) + gammaln(j + .5) - gammaln(i + j + 1)); io = lambda i, j: 8*be(i+2, j) - 8*be(i+1, j) + be(i, j)
    b = [1.0]
    for i in range(m): b.append(b[-1]*(-1.5 - i)/(i + 1))
    a = [a0, a2]
    for i in range(2, m): a.append(-sum(a[l]*b[i-l]*io(l, i-l) for l in range(i))/io(i, 0))
    return np.array(a)[::-1]

def determinant(c, w, h=0.04):
    G, vc, b = profile(c, w); m = int(np.ceil(vc**2/h)); h = vc**2/m; t = h*np.arange(m + 1); A = np.zeros((m + 1, 2)); A[0] = [1, 0]
    A[1:4, 0] = np.polyval(series(1, 0), t[1:4]); A[1:4, 1] = np.polyval(series(0, 1), t[1:4]); y, yw = GL(12); y = (y + 1)/2; yw = yw/2
    for i in range(4, m + 1):
        s = t[i]; l = np.arange(i); y1 = np.sqrt(h*(i - l)); y0 = np.sqrt(h*(i - l - 1)); Y = y0[:, None] + (y1 - y0)[:, None]*y; tt = np.maximum(s - Y*Y, 1e-300); v = np.sqrt(tt)
        W = (y1 - y0)[:, None]*yw*T4(v/np.sqrt(s))*k(G, Y*Y, v)/v; lam = (tt - t[:i][:, None])/h; cL, cR = (W*(1 - lam)).sum(1), (W*lam).sum(1)
        X = np.sqrt(h)*y; W0 = np.sqrt(h)*yw*T4(X/np.sqrt(s))*k(G, s - X*X, X)/np.sqrt(s - X*X); cL[0], cR[0] = (W0*(1 - X*X/h)).sum(), (W0*X*X/h).sum()
        A[i] = -(cL@A[:i] + cR[:-1]@A[1:i])/cR[-1]
    D = np.zeros((2, 2)); g, gw = GL(60); u = (g + 1)/2; r = np.linspace(0, 1, 4001)
    for x, jac in zip(b/vc*(1 - (1 - u)**2), b/vc*(1 - u)*gw):
        P = b/x; th = np.arcsin(vc/P)*r; v = P*np.sin(th); f = (1 + P*P)*T4(v/P)*k(G, P*P - v*v, v); w0 = np.sqrt(1 - x*x)*b*b/(x*x + b*b)
        L = np.array([np.trapezoid(f*np.interp(v*v, t, A[:, a]), th) for a in (0, 1)]); D[0] += jac*w0*L; D[1] += jac*w0*x*x*L
    return np.linalg.det(D)*c**4

def lnorm(l, j): return np.exp(.5*(np.log((2*l + 1)/2) + gammaln(l - j + 1) - gammaln(l + j + 1)))
def block_lowest(c, w, L, j=4):                    # planes z = P x_1, P = r/s, r^2+s^2 = 1; the rows are the harmonics P_l^4(s), the columns the harmonics in the stretched variable
    G, vc, b = profile(c, w); S = c + 1.0; ls = np.arange(j, L + 1, 2); x, gw = GL(L + 40); s, ws = x[x > 0], 2*gw[x > 0]; g, gg = GL(24)
    lam = 2*np.pi*np.array([eval_legendre(l, 0.) for l in ls]); T = np.zeros((len(s), len(ls)))
    for i, si in enumerate(s):                     # after the linear map diag(1,1,1/S) the plane has the slope Q = r/s, and v = S*Q*cos(chi)
        Q = np.sqrt(1 - si*si)/si; P = S*Q; ep = min(1/P, 1.); br = np.unique(np.clip(np.pi/2 - np.array([0, .7, 2, 5, 15, 40, 1e9])*ep, 0, np.pi/2)); br = np.unique(np.concatenate([br, [np.pi/4, np.pi/2, np.arccos(min(vc/P, 1.))]]))
        hl = np.diff(br)/2; ch = (((br[1:] + br[:-1])/2)[:, None] + hl[:, None]*g).ravel(); q = (hl[:, None]*gg).ravel(); v = P*np.cos(ch); y = v/S/np.sqrt(1 + (v/S)**2)
        f = 4*(1 + P*P)*k(G, P*P - v*v, v)*np.cos(j*ch)*np.sqrt(1 + (v/S)**2)*q
        T[i] = np.array([lnorm(l, j)*lpmv(j, l, y) for l in ls])@f/np.sqrt(1 + P*P)
    B = np.array([lnorm(l, j)*lpmv(j, l, s) for l in ls]); M = (B*ws)@T/lam[:, None]; ev = np.linalg.eigvals(M); re = ev[abs(ev.imag) < 1e-9].real
    return re[np.argmin(abs(re))]

print("c=6: zero of the determinant of (D_0,D_1) in w, step 0.08 and 0.04:", " ".join("%.4f" % brentq(lambda w: determinant(6., w, h), .5, .7, xtol=1e-4) for h in (.08, .04)), " (%.0fs)" % (time.time() - t0), flush=True)
for L in (60, 100): print("c=6: zero of the lowest eigenvalue of the block, degree <= %d: %.4f" % (L, brentq(lambda w: block_lowest(6., w, L), .5, .7, xtol=1e-4)), " (%.0fs)" % (time.time() - t0), flush=True)
def cylinder(a0, a2, v0=0.6, tmax=64.0, N=1200):   # solutions on the infinite cylinder, piecewise linear in t = v^2
    se = series(a0, a2, 60); h = (tmax - v0**2)/N; t = v0**2 + h*np.arange(N + 1); a = np.zeros(N + 1); a[0] = np.polyval(se, t[0]); g, gw = GL(40); u = (g + 1)/2*v0; gw = gw/2*v0; y, yw = GL(16); y = (y + 1)/2; yw = yw/2
    for i in range(1, N + 1):
        s = t[i]; F = np.sum(gw*np.polyval(se, u**2)*T4(u/np.sqrt(s))*(1 + s - u**2)**-1.5/np.sqrt(s - u**2)); l = np.arange(i); y1 = np.sqrt(h*(i - l)); y0 = np.sqrt(h*(i - l - 1)); Y = y0[:, None] + (y1 - y0)[:, None]*y; tt = s - Y**2
        W = (y1 - y0)[:, None]*yw*T4(np.sqrt(tt/s))*(1 + Y**2)**-1.5/np.sqrt(tt); lam = (tt - t[:i][:, None])/h; cL, cR = (W*(1 - lam)).sum(1), (W*lam).sum(1); a[i] = -(F + cL@a[:i] + cR[:-1]@a[1:i])/cR[-1]
    x = np.linspace(0, v0, 200)[:-1]; v = np.concatenate([x, np.sqrt(t)]); a = np.concatenate([np.polyval(se, x**2), a]); return v, a, np.trapezoid(a, v) + a[-1]*v[-1]/2
v, a0, m0 = cylinder(1, 0); v, a2, m2 = cylinder(0, 1); As = m2*a0 - m0*a2; J = lambda w: np.trapezoid((1 - w + w*v*v)*np.exp(-v*v)*As, v)
print("limit c -> infinity: zero of int psi_w A_* in w: %.3f" % brentq(J, 0, 1), " (%.0fs)" % (time.time() - t0))
