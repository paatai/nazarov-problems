# Curated by Paata Ivanisvili
"""Lemma 9 of constructor_A4.md.  (i) deterministic quadrature of E f(g), E f_-(g), f = |Tg|^-3 (A g_i^2 - D g_j^2), random eigenvalues between D and A, also many
equal extreme ones: quotient of the two sides of (5.4) and of the final inequality E f >= (1-D/A)(n-1)/(n+2)(pi/2) E f_-  (must be >= 1), and (5.3) against a direct 3-dim. cubature.
(ii) the position itself: r0 = 1 or 1+beta on zonal sets, T = diag(s,...,s,s_n), det T = 1: F(T) = E[r0/|Tw|] is maximized over ALL s (not only inside the set of the proof);
printed: |log(s_n/s)| at the maximum and the bound x0 from equality in (5.1).  The lemma says the maximum over the restricted set is interior.
usage: OPENBLAS_NUM_THREADS=1 python3 lemma9.py"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
rng = np.random.default_rng(7)
# v = tan^2(x) substitution on (0,pi/2), Gauss-Legendre
gx, gw = np.polynomial.legendre.leggauss(400)
x = (gx+1)*np.pi/4; w = gw*np.pi/4; v = np.tan(x)**2; dv = w*2*np.tan(x)/np.cos(x)**2
gt, gtw = np.polynomial.legendre.leggauss(200)
c3 = 2/np.sqrt(np.pi)
def parts(A, D, s2):
    """s2: the squares of the other n-2 eigenvalues"""
    rest = np.prod((1+2*np.outer(v, s2))**-.5, axis=1) if len(s2) else np.ones_like(v)
    Ef = c3*(dv*np.sqrt(v)*rest*((1+2*v*A)*(1+2*v*D))**-1.5*(A-D)).sum()
    a1, a2 = 2*v+1/A, 2*v+1/D
    t = np.pi/2+gt*np.pi/4; tw = gtw*np.pi/4                        # |theta - pi/2| < pi/4: y2^2 > y1^2
    ang = ((-np.cos(2*t))[None, :]*2/(np.outer(a1, np.cos(t)**2)+np.outer(a2, np.sin(t)**2))**2*tw[None, :]).sum(1)*2
    Em = c3*(dv*np.sqrt(v)*rest*ang/(2*np.pi*np.sqrt(A*D))).sum()
    bound = (2/np.pi)*np.sqrt(A*D)*c3*(dv*np.sqrt(v)*rest/((1+2*v*A)*(1+2*v*D))).sum()
    return Ef, Em, bound
for n in (3, 4, 7, 30, 200):
    q1, q2 = 9e9, 9e9
    for trial in range(3000):
        L = 10**rng.uniform(-3, 1); D, A = 1., np.exp(L)
        mode = trial % 4
        s2 = {0: np.exp(rng.uniform(0, L, n-2)), 1: np.full(n-2, A), 2: np.full(n-2, D), 3: np.where(rng.random(n-2) < .5, A, D)}[mode]
        Ef, Em, b = parts(A, D, s2)
        q1 = min(q1, b/Em); q2 = min(q2, Ef/((1-D/A)*(n-1)/(n+2)*(np.pi/2)*Em))
    print("n=%3d: min of bound(5.4)/E f_- = %.4f, min of E f/[(1-D/A)(n-1)/(n+2)(pi/2)E f_-] = %.4f  (3000 cases)" % (n, q1, q2))
A, D, B = 3., 1., 2.                                                # direct check of the integral formulas on the sphere, n = 3
u, uw = np.polynomial.legendre.leggauss(600); ph = (np.arange(1200)+.5)*2*np.pi/1200
sn = np.sqrt(1-u**2)[:, None]; W = [sn*np.cos(ph), sn*np.sin(ph), u[:, None]*np.ones(1200)]
f = (A*W[0]**2-D*W[1]**2)*(A*W[0]**2+D*W[1]**2+B*W[2]**2)**-1.5; m = lambda g: (g*uw[:, None]).sum()/2/1200
Ef, Em, b = parts(A, D, np.array([B])); inv = np.sqrt(2/np.pi)      # E|g|^-1 = sqrt(2/pi) for n = 3
print("n=3, (A,D,s^2)=(3,1,2): E f sphere*E|g|^-1 = %.10f, formula (5.3) %.10f;  E f_-: %.8f, %.8f" % (m(f)*inv, Ef, m(np.maximum(-f, 0))*inv, Em))
print("(ii) n, beta: largest |log(s_n/s)| at the maximum of F over 120 zonal sets; bound x0 from (5.1)")
for n in (3, 4, 7, 20):
    z = (np.arange(200000)+.5)/200000; wt = (1-z*z)**((n-3)/2.); wt /= wt.sum()
    for beta in (.003, .03, .2):
        lim = 2*(n+2)/(np.pi*(n-1))*beta
        x0 = -np.log(1-lim)/2 if lim < 1 else np.inf
        # cumulative sums give all sets {|z|<c} and {|z|>c} at once
        cs = np.searchsorted(z, np.linspace(.02, .98, 60)*min(1, 3/np.sqrt(n)))
        def Fv(yy):
            g = np.cumsum(np.exp(yy/n)/np.sqrt(1-z*z+np.exp(2*yy)*z*z)*wt); return g[cs], g[-1]
        ys = np.linspace(-min(3*x0, 2.), min(3*x0, 2.), 241); T1 = np.array([np.concatenate([g+beta*gc, g+beta*(g-gc)]) for gc, g in map(Fv, ys)])
        i = T1.argmax(0); big = np.abs(ys[i]).max()
        print("   n=%2d beta=%.3f: %.5f <= %.5f : %s" % (n, beta, big, x0, big <= x0))
