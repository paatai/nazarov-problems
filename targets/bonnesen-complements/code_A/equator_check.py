# Curated by Paata Ivanisvili
# (1) Leading coefficient at the equator (Theorem 3): for H_1 = e+(a+b)/2, H_2 = e+(b-a)/2, a = al*y^(2i+1), b = be*y^(2j+1),
#     M_1 - M_2 = kappa m (R/Q)^{2i+2j+1} W0 (2i+1)(2j+1) al be (c_i c_j - c_{i+j}) r^{2i+2j} (1+o(1)),  r^2 = 1-<u,e>^2.
# (2) Second order identity of Theorem 4: symbolic check of the reduction to y(1-y^2) w' = (1+(d-1)y^2) w, w = a'b'.
import numpy as np, sympy as sp
from scipy.special import roots_jacobi, beta, gamma
from scipy.optimize import brentq
from numpy.polynomial import polynomial as Po
def run(d, i, j, al, be, e2):
    m = (d-2)/2; kap = np.pi**m/gamma(m+1); c = lambda n: beta(n+.5, m)/beta(.5, m)
    v, w = roots_jacobi(80, m-1, m-1)
    def M(sg, r):
        H = np.zeros(2*max(i, j)+2); H[0] = 1; H[2] = e2; H[2*i+1] += sg*al/2; H[2*j+1] += be/2
        H1 = Po.polyder(H); H2 = Po.polyder(H1)
        P = lambda y: Po.polyval(y, H)-y*Po.polyval(y, H1)
        q = lambda y: P(y)+(1-y*y)*Po.polyval(y, H2); X = lambda y: y*Po.polyval(y, H)+(1-y*y)*Po.polyval(y, H1)
        N = lambda s, t: (1-r*r*t*t)*P(r*t)**2-(1-r*r)*(s-X(r*t)/r)**2
        Q = 1+2*e2
        def F(s, k):
            tp = brentq(lambda t: N(s, t), 0.3/Q, 2/Q, xtol=1e-15); tm = brentq(lambda t: N(s, t), -2/Q, -0.3/Q, xtol=1e-15)
            ce = (tp+tm)/2; h = (tp-tm)/2; t = ce+h*v; g = N(s, t)/(h*h*(1-v*v))
            if k == 0: return h**(2*m+1)*np.sum(w*(1-v*v)*g**m*q(r*t))
            return h**(2*m-1)*np.sum(w*g**(m-1)*(s-X(r*t)/r)*q(r*t))
        s0 = brentq(lambda s: F(s, 1), -0.2, 0.2, xtol=1e-14); return kap*F(s0, 0)
    Q = 1+2*e2; W0 = beta(.5, m)
    lead = kap*m*(1/Q)**(2*i+2*j+1)*W0*(2*i+1)*(2*j+1)*al*be*(c(i)*c(j)-c(i+j))
    for r in (0.2, 0.1, 0.05):
        print("  d=%d i=%d j=%d r=%.2f: (M_1-M_2)/r^%d = %.6f, predicted limit %.6f" % (d, i, j, r, 2*i+2*j, (M(1, r)-M(-1, r))/r**(2*i+2*j), lead))
run(3, 1, 1, 0.1, 0.15, 0.1); run(3, 1, 2, 0.1, 0.15, 0.1); run(4, 1, 1, 0.1, 0.15, -0.1); run(5, 1, 1, 0.1, 0.15, 0.1)
y, d = sp.symbols('y d'); a = sp.Function('a')(y); b = sp.Function('b')(y); w = a.diff(y)*b.diff(y)
e = (1-y**2)*w/2-(d-2)*a*b/2                                    # from equal central sections
lhs = e-y*e.diff(y)+(d-2)*(a-y*a.diff(y))*(b-y*b.diff(y))/2      # equal projections: lhs = 0
print("identity of Theorem 4:", sp.simplify(sp.expand(2*lhs-((1+(d-1)*y**2)*w-y*(1-y**2)*w.diff(y)))) == 0)
