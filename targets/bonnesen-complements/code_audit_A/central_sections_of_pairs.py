# Curated by Paata Ivanisvili
# Hostile audit A, remark R1: the pairs of [CSP] have different central sections.  Inputs of the proof:
# (1) a' has no zero on [y0,1] for y0 close to 1 and small eps: a' -> -beta_*(y^2/y0^2), and beta_*(1) != 0 in every dimension d != 4;
# (2) latitudes n_+(t), -n_-(t) of the normals of K_1 at the boundary points in the directions of latitude t and -t:
#     n_+(t) - n_-(t) = -2 eps (1-t^2) a'(t) + O(eps^2 (1-t^2)).
# (3) Illustration, d = 3, y0 = 0.9, eps = 0.05: the even part of rho^(d-1) changes for a perturbation of the type (2.1) of [CSP].
import sympy as sp, numpy as np
from numpy.polynomial import polynomial as Po
from scipy.optimize import brentq
from scipy.integrate import quad
print('Curated by Paata Ivanisvili\n')
D = sp.symbols('D', positive=True)                                            # D = d-1
c = lambda j: sp.prod([sp.Rational(2*i+1)/(2*i+D) for i in range(j)]); rho = lambda j: sp.together(c(j)/(1-c(j)))
b5 = sp.factor(sp.simplify(rho(2)-2*rho(3)+rho(4))); print('d>=5: beta_*(1) =', b5)
num = sp.Poly(sp.numer(b5), D); print('   numerator shifted by D = 4+s:', sp.factor(num.as_expr().subs(D, 4+sp.symbols('s'))).expand())
dl = [sp.Rational(-4, 5), sp.Rational(13, 5), sp.Rational(-14, 5), 1]; c3 = [c(j).subs(D, 2) for j in range(1, 5)]
bet = [x/(1-y) for x, y in zip(dl, c3)]; print('d=3: beta_*(1) =', sum(bet), '=', float(sum(bet)))
y0, eps, d = .9, .05, 3
w = np.linspace(1, 1/y0**2, 200); print('d=3: beta_* on [1,1/y0^2] between', min(sum(float(b)*x**(j+1) for j, b in enumerate(bet)) for x in w), max(sum(float(b)*x**(j+1) for j, b in enumerate(bet)) for x in w))
A = np.zeros(9)
for j, b in enumerate(bet): A[2*j+2] = -float(b)/y0**(2*j+2)
a = Po.polyint(A); H = eps*a; H[0] += 1; H1 = Po.polyder(H); H2 = Po.polyder(H1)
p1 = lambda y: Po.polyval(y, H)-y*Po.polyval(y, H1)
def zeta(y): return 0. if y <= y0 else 2e-4*np.exp(-.02/(y-y0))
def body(z):                                  # (X, r) as functions of the normal latitude y, for the body (2.1) of [CSP] with zeta = z
    p = lambda y: (p1(y)**(d-1)+np.sign(y)*z(abs(y)))**(1/(d-1))
    Ht = lambda y: Po.polyval(y, H)-(y*quad(lambda t: (p(np.sign(y)*t)-p1(np.sign(y)*t))/t**2, y0, abs(y), epsabs=1e-15, epsrel=1e-13)[0]*np.sign(y) if abs(y) > y0 else 0.)
    # X = yH+(1-y^2)H', H' = (H-p)/y
    X = lambda y: y*Ht(y)+(1-y*y)*(Ht(y)-p(y))/y if y else Po.polyval(0., H1); return X, (lambda y: np.sqrt(1-y*y)*p(y))
def radial(B, t):                             # latitude of the normal and radial function in the direction of latitude t
    X, r = B; F = lambda y: X(y)*np.sqrt(1-t*t)-r(y)*t; y = brentq(F, max(-1, t-.2), min(1, t+.2), xtol=1e-15); return y, np.hypot(X(y), r(y))
B1, B2 = body(lambda y: 0.), body(zeta)
for t in (.895, .8995, .9005, .905, .92, .95):
    yp, rp = radial(B1, t); ym, rm = radial(B1, -t); _, sp_ = radial(B2, t); _, sm = radial(B2, -t)
    print('t=%.4f  n_+ - n_- = %.3e  (first order %.3e)   rho_2^2(t)+rho_2^2(-t)-rho_1^2(t)-rho_1^2(-t) = %.2e' % (t, yp+ym, -2*eps*(1-t*t)*Po.polyval(t, A), sp_**2+sm**2-rp**2-rm**2))
