# Curated by Paata Ivanisvili
# Check of the formula for D_w M in the proof of Lemma 3 of constructor_A2.md (with the kernels k_+-), d = 3, 5, at a body with eps = 0.2:
# central difference of M_K in the direction eta, against 2 m kappa x^((3-d)/2) eps (-J_+ + J_-).
from mpmath import mp, mpf, sqrt, quad, gamma, pi, findroot, sin, cos
mp.dps = 20
GL = dict(method='gauss-legendre')
def kap(n): return pi**(mpf(n)/2)/gamma(mpf(n)/2+1)
def body(d, eps, w, wp):
    a = mpf(1)/(d-1)
    p = lambda y: (1+eps*w(y))**a
    q = lambda y: p(y)-(1-y*y)*(eps*wp(y)/y if y != 0 else mpf(0))*(1+eps*w(y))**(a-1)*a      # w' / y is a polynomial
    X = lambda y: (1-y*quad(lambda t: (p(t)-1)/t**2, [0, y], **GL)-(1-y*y)*p(y))/y
    return p, q, X
def section(d, x, B, tau0):
    p, q, X = B; m = mpf(d-2)/2
    N = lambda tau, y: x*(1-y*y)*p(y)**2-(1-x)*(tau-X(y))**2
    def ends(tau):
        s = sqrt(x); return findroot(lambda y: N(tau, y), (s, s+0.01)), findroot(lambda y: N(tau, y), (-s, -s-0.01))
    def I(tau, power):
        yp, ym = ends(tau); c, h = (yp+ym)/2, (yp-ym)/2
        f = lambda ph: (N(tau, c+h*sin(ph))**(m-1)*(tau-X(c+h*sin(ph))) if power == 0 else N(tau, c+h*sin(ph))**m)*q(c+h*sin(ph))*h*cos(ph)
        return quad(f, [-pi/2, -pi/4, mpf('0.01'), pi/4, pi/2], maxdegree=5, **GL)
    tau = findroot(lambda t: I(t, 0), (tau0, tau0+mpf('0.001')), tol=1e-20)
    return tau, kap(d-2)*x**(mpf(1-d)/2)*I(tau, 1), ends(tau), N
def run(d, eps, x):
    m = mpf(d-2)/2; w = lambda y: y**3-y**5; wp = lambda y: 3*y**2-5*y**4; eta = lambda y: y**5-mpf(1)/2*y**7; etap = lambda y: 5*y**4-mpf(7)/2*y**6
    h = mpf('1e-4'); M = {}
    for s in (1, -1):
        M[s] = section(d, x, body(d, eps, lambda y: w(y)+s*h*eta(y), lambda y: wp(y)+s*h*etap(y)), mpf('-0.01'))[1]
    fd = (M[1]-M[-1])/(2*h)
    B = body(d, eps, w, wp); p, q, X = B; tau, M0, (yp, ym), N = section(d, x, B, mpf('-0.01')); J = {}
    for s, ye in ((1, yp), (-1, -ym)):
        Q = lambda y: N(tau, s*y)/(ye-y)
        def k(t):
            return gamma(m+1)/((d-1)*p(s*t)**(d-2)*t*t)*quad(lambda v: 2*v**(2*m-1)*(lambda y: Q(y)**(m-1)*p(s*y)*q(s*y)*y)(t+(1-v*v)*(ye-t)), [0, 1], maxdegree=4, **GL)   # 1-theta = v^2
        J[s] = quad(lambda r: k(ye-r*r)*r**(2*m)*eta(ye-r*r)*2*r, [0, sqrt(ye)], maxdegree=4, **GL)/gamma(m+1)
    lin = 2*m*kap(d-2)*x**(mpf(3-d)/2)*eps*(-J[1]+J[-1])
    print('d=%d: central difference %s   formula %s' % (d, mp.nstr(fd, 9), mp.nstr(lin, 9)))
run(3, mpf('0.2'), mpf('0.5')); run(5, mpf('0.2'), mpf('0.5'))
