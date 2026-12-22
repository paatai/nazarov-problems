# Curated by Paata Ivanisvili
# (1) Leading coefficient at the equator (Theorem 3): for H_1 = e+(a+b)/2, H_2 = e+(b-a)/2, a = al*y^(2i+1), b = be*y^(2j+1),
#     max section difference = (1/2) r^{2i+2j} * 2 kappa m (R/Q)^{2i+2j+1} W0 (2i+1)(2j+1) al be (c_i c_j - c_{i+j}) + ...,  r^2 = 1-<u,e>^2.
# (2) Second order identities of Theorem 4: symbolic check of the reduction to y(1-y^2) w' = (1+(d-1)y^2) w, w = a'b'.
import sys
from mpmath import mp, mpf, quad, findroot, beta, gamma, pi, sqrt, diff
mp.dps = 30
def run(d, i, j, al, be, e2):
    m = mpf(d-2)/2; kap = pi**(mpf(d-2)/2)/gamma(mpf(d-2)/2+1)
    c = lambda n: beta(n+mpf(1)/2, m)/beta(mpf(1)/2, m)
    def body(sg):
        # H = 1+e2*y^2 + (sg*a+b)/2
        ca, cb = sg*al/2, be/2
        H = lambda y: 1+e2*y**2+ca*y**(2*i+1)+cb*y**(2*j+1)
        H1 = lambda y: 2*e2*y+(2*i+1)*ca*y**(2*i)+(2*j+1)*cb*y**(2*j)
        H2 = lambda y: 2*e2+(2*i+1)*2*i*ca*y**(2*i-1)+(2*j+1)*2*j*cb*y**(2*j-1)
        p = lambda y: H(y)-y*H1(y); q = lambda y: p(y)+(1-y*y)*H2(y); X = lambda y: y*H(y)+(1-y*y)*H1(y)
        return p, q, X
    def M(sg, r):
        p, q, X = body(sg)
        N = lambda s, t: (1-r*r*t*t)*p(r*t)**2-(1-r*r)*(s-X(r*t)/r)**2
        Q = 1+2*e2
        def ends(s):
            tp = findroot(lambda t: N(s, t), 1/Q, tol=1e-24); tm = findroot(lambda t: N(s, t), -1/Q, tol=1e-24); return tm, tp
        def F(s, k):         # k=0: area, k=1: balance integral
            tm, tp = ends(s); ce = (tm+tp)/2; h = (tp-tm)/2
            def g(th):
                t = ce+h*mp.sin(th); n = N(s, t)
                if n <= 0: return mpf(0)
                w = h*mp.cos(th)
                return w*(n**m*q(r*t) if k == 0 else n**(m-1)*(s-X(r*t)/r)*q(r*t))
            return quad(g, [-pi/2, -pi/4, 0, pi/4, pi/2])
        s0 = findroot(lambda s: F(s, 1), (mpf(0), mpf('0.001')), solver='secant', tol=1e-18)
        return kap*F(s0, 0)
    R = mpf(1); Q = 1+2*mpf(e2); W0 = R**(2*m-1)*beta(mpf(1)/2, m)
    lead = kap*m*(R/Q)**(2*i+2*j+1)*W0*(2*i+1)*(2*j+1)*al*be*(c(i)*c(j)-c(i+j))
    for r in (mpf('0.2'), mpf('0.1'), mpf('0.05')):
        D = M(1, r)-M(-1, r)
        print("  d=%d i=%d j=%d r=%s: (M_1-M_2)/r^%d = %s, predicted limit %s" % (d, i, j, mp.nstr(r, 3), 2*i+2*j, mp.nstr(D/r**(2*i+2*j), 9), mp.nstr(lead, 9)))
run(3, 1, 1, mpf('0.3'), mpf('0.5'), mpf('0.1'))
run(3, 1, 2, mpf('0.3'), mpf('0.5'), mpf('0.1'))
run(4, 1, 1, mpf('0.3'), mpf('0.5'), mpf('-0.1'))
run(5, 1, 1, mpf('0.3'), mpf('0.5'), mpf('0.1'))
import sympy as sp
y, d = sp.symbols('y d'); a = sp.Function('a')(y); b = sp.Function('b')(y)
w = a.diff(y)*b.diff(y)
e = (1-y**2)*w/2-(d-2)*a*b/2                                    # from equal central sections
lhs = e-y*e.diff(y)+(d-2)*(a-y*a.diff(y))*(b-y*b.diff(y))/2      # equal projections: lhs = 0
print("identity of Theorem 4:", sp.simplify(sp.expand(2*lhs-((1+(d-1)*y**2)*w-y*(1-y**2)*w.diff(y)))) == 0)
