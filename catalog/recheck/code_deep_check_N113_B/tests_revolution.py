# Curated by Paata Ivanisvili
"""Floating-point tests on bodies of revolution K in R^n (axis v, t = theta.v).  No certificates.
(1) A(IK)/A(K) against Theorem 1.2;   (2) formula (1.4) Pi_j(U.e) = r j eta_{j-1} Pi_j(theta_e f) and the fractions p_i;
(3) Lemma 5.1 (signed cosine estimate), its two identities and Lemma 5.2's algebra;   (4) Lemma 10.1 (heat) and Lemma 10.2 (tail)."""
import numpy as np
from scipy.special import roots_gegenbauer, gammaln, eval_gegenbauer
from math import comb, factorial
from scipy.interpolate import CubicSpline
import sys
np.set_printoptions(precision=6)

def nodes(n, N=600):
    """nodes/weights for t = theta.v under sigma on S^{n-1}: density (1-t^2)^{(n-3)/2}"""
    if n < 150:
        x, w = roots_gegenbauer(N, (n-2)/2); return x, w/w.sum()
    ph = (np.arange(20000)+.5)/20000*np.pi - np.pi/2          # t = sin(ph)
    lw = (n-2)*np.log(np.cos(ph)); w = np.exp(lw-lw.max()); return np.sin(ph), w/w.sum()
def lse(l, w): m = l.max(); return m + np.log((w*np.exp(l-m)).sum())
class Rev:
    def __init__(s, n, logrho):                 # logrho(t) even, t in [-1,1]
        s.n = n; s.lr = logrho; s.t, s.w = nodes(n); s.L = logrho(s.t)
    def data(s, L=None):
        n = s.n; L = s.L if L is None else L
        lV = lse(n*L, s.w); p = s.w*np.exp((n)*L-lV)
        c1 = n*(p*np.exp(2*L)*s.t**2).sum(); c2 = n*(p*np.exp(2*L)*(1-s.t**2)).sum()/(n-1)
        return lV, c1, c2, .5*(np.log(c1)+(n-1)*np.log(c2))-lV
    def funk_log(s, lf, c):                     # log R(exp(lf(t)))(u), u.v = c
        x, w = nodes(s.n-1); c = np.atleast_1d(c); out = np.empty(len(c))
        for i, ci in enumerate(c): out[i] = lse(lf(np.sqrt(1-ci*ci)*x), w)
        return out
def cyl(t): t = np.abs(t); return -np.log(np.maximum(t, np.sqrt(np.maximum(1-t*t, 1e-300))))
def cone(t): t = np.abs(t); return -np.log(t+np.sqrt(np.maximum(1-t*t, 0)))
def psum(p): return lambda t: -np.log(np.abs(t)**p+np.maximum(1-t*t, 0)**(p/2))/p
def slab(h): return lambda t: np.minimum(0, np.log(h)-np.log(np.maximum(np.abs(t), 1e-300)))
def lens(h):                                    # conv(ball, +-h e_1), h>1
    al = np.arccos(1/h)
    return lambda t: np.where(np.arccos(np.minimum(np.abs(t), 1)) < al, -np.log(np.cos(al-np.arccos(np.minimum(np.abs(t), 1)))), 0.)
def grid(n, N, span=9.):                        # t = sin(phi) on the scale 1/sqrt n, uniform in phi
    m = min(span/np.sqrt(n), np.pi/2); ph = (np.arange(N)+.5)/N*2*m-m; return np.sin(ph), (n-2)*np.log(np.cos(ph))
def lse0(l): m = l.max(); return m+np.log(np.exp(l-m).sum())
class Rev2:
    """K in covariance position C_K = I (essential for the accuracy of the n-th powers)"""
    def __init__(s, n, f, N):
        s.n, s.f = n, f; s.t, s.lw = grid(n, N); s.l0 = lse0(s.lw); s.x, s.lx = grid(n-1, N); s.x0 = lse0(s.lx); s.s1 = s.s2 = 0.
        for _ in range(3): c1, c2 = s.stats(s.lr(s.t))[1:3]; s.s1 += .5*np.log(c1); s.s2 += .5*np.log(c2)
    def lr(s, t): q = np.exp(2*s.s1)*t*t+np.exp(2*s.s2)*(1-t*t); return s.f(t*np.exp(s.s1)/np.sqrt(q))-.5*np.log(q)
    def stats(s, L):
        n = s.n; e = n*L+s.lw; lV = lse0(e)-s.l0; p = np.exp(e-e.max()); p /= p.sum()
        c1 = n*(p*np.exp(2*L)*s.t**2).sum(); c2 = n*(p*np.exp(2*L)*(1-s.t**2)).sum()/(n-1); return lV, c1, c2, .5*(np.log(c1)+(n-1)*np.log(c2))-lV
    def ab(s, m=500):
        a = s.stats(s.lr(s.t))[3]; g = np.linspace(0, min(np.abs(s.t).max(), 1.), m)
        lz = np.array([lse0((s.n-1)*s.lr(np.sqrt(max(1-c*c, 0.))*s.x)+s.lx)-s.x0 for c in g])
        return a, s.stats(CubicSpline(g, lz, bc_type=((1, 0.), 'not-a-knot'))(np.abs(s.t)))[3]
def part1():
    print("(1) b/a = A(IK)/A(K); Theorem 1.2 claims b/a <= .70*475/n for n >= 475")
    for n, Ns in ((47, (6000, 24000)), (475, (24000, 96000)), (1000, (24000, 96000))):
        for nm, f in (('cylinder', cyl), ('double cone', cone), ('p=1.5', psum(1.5)), ('p=6', psum(6)), ('slab 1/sqrt n', slab(1/np.sqrt(n)))):
            r = [Rev2(n, f, N).ab() for N in Ns]; print("  n=%d %-14s a=%.5f  b/a = %.2e (grid %d), %.2e (grid %d);  bound %s" % (n, nm, r[1][0], r[0][1]/r[0][0], Ns[0], r[1][1]/r[1][0], Ns[1], '%.3f' % (.7*475/n) if n >= 475 else '-'), flush=True)
def part2(n=9):
    x, w = nodes(n, 400); lam = (n-2)/2
    f = np.exp((n-1)*psum(1.6)(x)); f = f/(w*f).sum()
    # remove the second harmonic by a linear change x1 -> kx1
    def ff(k):
        lr = lambda t: psum(1.6)(t*np.exp(k)/np.sqrt(np.exp(2*k)*t*t+1-t*t)) - .5*np.log(np.exp(2*k)*t*t+1-t*t)
        g = np.exp((n-1)*lr(x)); return g/(w*g).sum(), lr
    lo, hi = -3., 3.
    for _ in range(80):
        m = (lo+hi)/2; g, _ = ff(m)
        if (w*g*(n*x*x-1)).sum() > 0: lo = m
        else: hi = m
    f, lr = ff(lo); K = Rev(n, lr); lc = np.log((w*np.exp((n-1)*lr(x))).sum())
    G = lambda j: eval_gegenbauer(j, lam, x)
    coef = lambda h, j: (w*h*G(j)).sum()/(w*G(j)**2).sum()
    eta = {0: 1.}; 
    for j in range(0, 20, 2): eta[j+2] = -(j+1)/(n+j-1)*eta[j]
    # z = R f by direct integration over the equator, and derivative
    z = np.exp(K.funk_log(lambda t: (n-1)*lr(t), x)-lc)
    print("(2) n=%d: second harmonic of f: %.1e;  R acts by eta_j: max error %.1e" % (n, coef(f, 2), max(abs(coef(z, j)-eta[j]*coef(f, j)) for j in range(0, 14, 2))))
    h = 1e-5; zf = lambda c: np.exp(K.funk_log(lambda t: (n-1)*lr(t), c)-lc)
    c = np.clip(x, -1+2e-5, 1-2e-5); dz = (zf(c+h)-zf(c-h))/(2*h)
    U = (z-1)*x - (1-x*x)*dz                                # U.e / r for e = v
    print("    j, coefficient of U.v/r, j eta_{j-1} * coefficient of t f:")
    for j in (1, 3, 5, 7, 9): print("     %d  %.10f  %.10f" % (j, coef(U, j), j*eta[j-1]*coef(x*f, j) if j > 1 else 0.))
    # total energies: |z theta - grad z|^2 against sum (1+lambda_i)|z_i|^2
    tot = (w*((z-1)**2+(1-x*x)*dz**2)).sum(); s = sum((1+i*(n+i-2))*(coef(z, i)**2*(w*G(i)**2).sum()) for i in range(4, 40, 2))
    print("    <(z-1)^2+|grad z|^2> = %.10f, sum (1+lambda_i)|z_i|^2 = %.10f" % (tot, s))
def part3():
    print("(3) Lemma 5.1 and the algebra of Lemma 5.2 on bodies of revolution with C_T = I; k = max r/h_{Gamma T}")
    for n, nm, f in ((3, 'cone', cone), (3, 'cylinder', cyl), (5, 'p=1.2', psum(1.2)), (10, 'cylinder', cyl), (10, 'slab', slab(.4)), (23, 'p=6', psum(6)), (23, 'cone', cone), (40, 'cylinder', cyl)):
        # covariance position: rho_T(t) with axes scaled
        K = Rev(n, f); lV, c1, c2, a = K.data(); s1, s2 = np.log(c1)/2, np.log(c2)/2
        def lr(t, f=f, s1=s1, s2=s2):
            # direction theta of T=diag(e^-s1,e^-s2)K : pull back
            q = np.exp(2*s1)*t*t+np.exp(2*s2)*(1-t*t); return f(t*np.exp(s1)/np.sqrt(q)) - .5*np.log(q)
        T = Rev(n, lr); r = np.exp(T.L); x, w = T.t, T.w; A_ = (w*r**n).sum(); lV, c1, c2, a = T.data()
        M = np.exp(.5*np.log(np.pi)+gammaln((n+1)/2)-gammaln(n/2))
        # cosine transform of D=r^{n+1}: h(e) = M int |e.v| D; e with e.v0 = c
        xs, ws = nodes(n-1, 300)
        def cosD(c):
            # average over theta = t v0 + sqrt(1-t^2) omega, e = c v0 + sqrt(1-c^2) omega0
            return M*sum(wi*Di*(ws*np.abs(c*ti+np.sqrt(max(1-c*c, 0)*(1-ti*ti))*xs)).sum() for ti, wi, Di in zip(x, w, r**(n+1)))
        hG = np.array([cosD(c) for c in x])/A_; k = (r/hG).max()
        Y, D, U = r**(n+2), r**(n+1), r**n; cm = 1/((n+1)*(n+3)); cp = 3*cm/(n+5); mean = lambda g: (w*g).sum()
        res = []
        for l in (1., 1.04, .7):
            Lh = 4*A_*(mean(Y*r)/k-mean(D)); Rh = cm/l*mean((Y-l*D)**2)+cp/l*(mean((Y+l*D)**2)-mean(Y+l*D)**2); res.append((Lh, Rh, Lh <= Rh))
        F = (cm*r**(n+2)/(r+1)+cp*((r+1)*sum((n+1-i)*r**i for i in range(n+1))+n+2+1/(r+1)))/4
        W = U+n*(U-Y)/2; idn = [mean(Y*r-D)-mean(U*(r+1)*(r-1)**2), np.abs(cm*(Y-D)**2+cp*((Y+D-2)**2-4*(1-W))-4*U*(r+1)*(r-1)**2*F).max()]
        print("  n=%d %-9s C_T=(%.6f,%.6f) A=%.4f k=%.4f  (5.5): %s ; identities: %.1e %.1e" % (n, nm, c1, c2, A_, k, ["%.4f<=%.4f %s" % t for t in res], idn[0], idn[1]))
if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else '123'
    if '1' in k: part1()
    if '2' in k: part2(); part2(5)
    if '3' in k: part3()
