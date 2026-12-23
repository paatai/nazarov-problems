# Curated by Paata Ivanisvili
# Second order at the ball for two bodies H_i = 1+eps*o_i (o_i odd), a = o_1-o_2, b = o_1+o_2:
#   A_{K_1}-A_{K_2} = eps^2 int_{C_u} [ (d-2)/2 a b - (1-y^2)/2 a'b' ] + O(eps^4)                         (used for (4.3))
#   (M_{K_1}-M_{K_2}) - (A_{K_1}-A_{K_2}) = eps^2 (1/2)|C| <a'><b'> (1-x) + O(eps^4),  <.> = mean over C_u, x = 1-<u,e>^2   (used after (4.4))
import numpy as np
from scipy.special import roots_jacobi, gamma, beta
from scipy.optimize import brentq
from numpy.polynomial import polynomial as Po
def test(d, c1, c2, x, eps=1e-2):
    m = (d-2)/2; kap = np.pi**m/gamma(m+1); v, w = roots_jacobi(80, m-1, m-1)
    def vals(o):
        H = np.zeros(8); H[0] = 1; H[:len(o)] += eps*np.array(o); H1 = Po.polyder(H); H2 = Po.polyder(H1)
        p = lambda y: Po.polyval(y, H)-y*Po.polyval(y, H1); q = lambda y: p(y)+(1-y*y)*Po.polyval(y, H2); X = lambda y: y*Po.polyval(y, H)+(1-y*y)*Po.polyval(y, H1)
        N = lambda t, y: x*(1-y*y)*p(y)**2-(1-x)*(t-X(y))**2
        def F(t, k):
            r = np.sqrt(x); yp = brentq(lambda y: N(t, y), .4*r, min(1.3*r, 1.1), xtol=1e-15); ym = brentq(lambda y: N(t, y), -min(1.3*r, 1.1), -.4*r, xtol=1e-15)
            c = (yp+ym)/2; h = (yp-ym)/2; y = c+h*v; g = N(t, y)/(h*h*(1-v*v))
            return h**(2*m+1)*np.sum(w*(1-v*v)*g**m*q(y)) if k == 0 else h**(2*m-1)*np.sum(w*g**(m-1)*(t-X(y))*q(y))
        t0 = brentq(lambda t: F(t, 1), -.06, .06, xtol=1e-15); f = kap*x**((1-d)/2)
        return f*F(0.0, 0), f*F(t0, 0)
    A1, M1 = vals(c1); A2, M2 = vals(c2)
    a = np.array(c1)-np.array(c2); b = np.array(c1)+np.array(c2); a1 = Po.polyder(a); b1 = Po.polyder(b)
    y = np.sqrt(x)*v; mean = lambda f: np.sum(w*f)/w.sum(); C = 2*np.pi**((d-1)/2)/gamma((d-1)/2)
    P = lambda c: Po.polyval(y, c)
    pa = C*mean((d-2)/2*P(a)*P(b)-(1-y*y)/2*P(a1)*P(b1)); pm = C/2*(1-x)*mean(P(a1))*mean(P(b1))
    print("  d=%d x=%.2f: A: %.6f (formula %.6f)   M-A: %.6f (formula %.6f)" % (d, x, (A1-A2)/eps**2, pa, ((M1-M2)-(A1-A2))/eps**2, pm))
for d in (3, 4, 5, 7):
    for x in (0.3, 0.8): test(d, [0, .3, 0, 1., 0, -.6], [0, -.2, 0, .4, 0, .5], x)
