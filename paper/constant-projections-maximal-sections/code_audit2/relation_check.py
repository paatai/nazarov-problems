# Curated by Paata Ivanisvili
"""Independent test of Proposition 7.4 (c) for m=1 (d=5): an invariant body given by its support function
h(theta)=1+eps*cos(3 theta)+... on S^4.  P_K from the surface area measure (density r0*r1*r2*r3 as function of theta), A_K from the radial function,
both expanded in the invariant harmonics Q_j; check l_1(P_K-A_K)=0."""
import numpy as np
from scipy.special import eval_legendre
from numpy.polynomial.legendre import leggauss
m = 1; n = 4
def mult(kind, k):                                   # Funk-Hecke multipliers on S^4 for |t| and for the equator, k even
    x, w = leggauss(400); x = (x+1)/2; w = w/2
    from scipy.special import eval_gegenbauer as G
    lam = 1.5; P = lambda t: G(k, lam, t)/G(k, lam, 1.)
    s3 = 2*np.pi**2                                  # |S^3|
    if kind == 'C': return s3*2*np.sum(w*x*P(x)*(1-x*x))
    return s3*P(0.)
J = 48
X, W = leggauss(600)                                 # s=cos 3theta uniform on [-1,1] for m=1
th = np.arccos(X)/3
def coef(f):  return np.array([np.sum(W*f*eval_legendre(j, X))*(2*j+1)/2 for j in range(0, J+1, 2)])
def test(c):
    def h(t): return 1+sum(a*np.cos(3*k*t) for k, a in c)
    def h1(t): return sum(-3*k*a*np.sin(3*k*t) for k, a in c)
    def h2(t): return sum(-9*k*k*a*np.cos(3*k*t) for k, a in c)
    r = [h2(th)+h(th)]+[h(th)+h1(th)/np.tan(th-k*np.pi/3) for k in range(3)]
    F = np.prod(r, 0); assert min(x.min() for x in r) > 0
    # radial function: position angle xi=th+arctan(h'/h), |y|^2=h^2+h'^2; invert xi(th)
    tt = np.linspace(0, np.pi/3, 200001); xi = tt+np.arctan(h1(tt)/h(tt)); rad = np.sqrt(h(tt)**2+h1(tt)**2)
    rho = np.interp(th, xi, rad)
    cP = coef(F)*np.array([mult('C', 3*j) for j in range(0, J+1, 2)])/2
    cA = coef(rho**n/n)*np.array([mult('R', 3*j) for j in range(0, J+1, 2)])
    d = cP-cA
    from numpy.polynomial import legendre as Le
    full = np.zeros(J+1); full[::2] = d; po = Le.leg2poly(full)
    l1 = po[0]-sum(po[i]/(i-1) for i in range(2, J+1, 2))
    S4 = 8*np.pi**2/3; print("  coefficients", c, " mean(P-A) %.6e  l_1(P-A) %.2e" % (d[0], l1), " P(0..1): %.5f %.5f" % (Le.legval(0, np.r_[[v for x in cP for v in (x, 0)]][:-1]), Le.legval(1, np.r_[[v for x in cP for v in (x, 0)]][:-1])))
print("m=1: l_1(P_K-A_K) for invariant bodies in R^5 (expected 0)")
test([(1, .05)]); test([(1, .03), (2, .01)]); test([(1, -.04), (2, .008), (3, .003)]); test([(2, .02)])
