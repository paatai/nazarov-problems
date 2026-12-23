# Curated by Paata Ivanisvili
# Check of Lemma 2 of constructor_A2.md (second-order coefficient of M_K and first-order lag of the end latitudes) for d = 3, 4, 5, 6,
# with the test function w(y) = y^3 - 2 y^5 (odd, not constant near 0, but H is smooth). M_K is computed from (F3) with 20 digits.
from mpmath import mp, mpf, sqrt, quad, gamma, pi, findroot, diff
mp.dps = 20
def kap(n): return pi**(mpf(n)/2)/gamma(mpf(n)/2+1)
w  = lambda y: y**3-2*y**5
wp = lambda y: 3*y**2-10*y**4
def run(d, eps, x):
    m = mpf(d-2)/2
    p = lambda y: (1+eps*w(y))**(mpf(1)/(d-1))                     # w is odd, so this is p(+-|y|)
    dp = lambda y: eps*wp(y)*(1+eps*w(y))**(mpf(1)/(d-1)-1)/(d-1)
    q = lambda y: p(y)-(1-y*y)*(dp(y)/y if y != 0 else 0)
    I = lambda y: quad(lambda t: (p(t)-1)/t**2, [0, y], method='gauss-legendre') if y != 0 else mpf(0)
    X = lambda y: (1-y*I(y)-(1-y*y)*p(y))/y if y != 0 else -I(0)
    def N(tau, y): return x*(1-y*y)*p(y)**2-(1-x)*(tau-X(y))**2
    def ends(tau):
        s = sqrt(x); return findroot(lambda y: N(tau, y), (s, s+eps/10)), findroot(lambda y: N(tau, y), (-s, -s-eps/10))
    def DA(tau, power):                                            # int N^(m-1) (tau-X) q dy, or int N^m q dy
        yp, ym = ends(tau); c, h = (yp+ym)/2, (yp-ym)/2
        f = lambda ph: (N(tau, c+h*mp.sin(ph)) ** (m-1)*(tau-X(c+h*mp.sin(ph))) if power == 0 else N(tau, c+h*mp.sin(ph))**m)*q(c+h*mp.sin(ph))*h*mp.cos(ph)
        return quad(f, [-pi/2, -pi/4, 0, pi/4, pi/2], method='gauss-legendre', maxdegree=5)
    g = lambda z: -(mpf(3)/2*z**2-mpf(10)/4*z**4)/(d-1)            # g_w
    c0 = 1/quad(lambda t: (1-t*t)**(mpf(d-4)/2), [0, 1])
    E = lambda f: c0*quad(lambda ph: f(mp.sin(ph))*mp.cos(ph)**(d-3), [0, pi/2])
    S = sqrt(x); Eg = E(lambda t: g(S*t)); Var = E(lambda t: g(S*t)**2)-Eg**2; W = g(S)-Eg
    tau = findroot(lambda t: DA(t, 0), (eps*Eg, eps*Eg*mpf('1.01')), tol=1e-22)
    M = kap(d-2)*x**(mpf(1-d)/2)*DA(tau, 1); yp, ym = ends(tau)
    gam = pi**(mpf(d-1)/2)/gamma(mpf(d-1)/2)                         # |S^{d-2}|/2
    return (M-kap(d-1))/eps**2, -gam*(1-x)*Var, (yp-S)/eps, -(1-x)*W
for d in (3, 4, 5, 6):
    a = run(d, mpf('0.01'), mpf('0.49')); b = run(d, mpf('0.005'), mpf('0.49'))
    r2 = (4*b[0]-a[0])/3; l = 2*b[2]-a[2]                          # Richardson: M is even in eps
    print('d=%d: (M-kappa)/eps^2 -> %s, formula %s | (y_+ - S)/eps -> %s, formula %s' % (d, mp.nstr(r2, 9), mp.nstr(a[1], 9), mp.nstr(l, 7), mp.nstr(a[3], 7)))
