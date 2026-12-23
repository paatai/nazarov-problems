# Curated by Paata Ivanisvili
# Hostile audit A, Theorem 4: the second-order identities, tested on H_1 = 1 + eps (a+b)/2 + eps^2 e, H_2 = 1 + eps (b-a)/2
# with odd polynomials a, b and an even polynomial e; x = 1 - <u,e>^2.   S(H_1) - S(H_2) = eps^2 (D S[e] + D^2 S[a,b]/2) + O(eps^4).
# (A) central sections (slice of the body of revolution through 0) against  int_{S cap u^perp} [ e + (d-2)/2 ab - (1-y^2) a'b'/2 ];
# (M) maximal sections minus central sections against  (1/2) (int (x-y^2)^(m-1) a')(int (x-y^2)^(m-1) b') * const;
# (P) projections (volume of the body of revolution in R^(d-1) with support function H(sqrt(x) z)): with e from (4.1) the difference is O(eps^4);
# (S) symbolic: (4.1) and (4.3) give y(1-y^2)w' = (1+(d-1)y^2)w, w = a'b'; solution y(1-y^2)^(-d/2);  (B) ball: N = x-(y-(1-x)t)^2-x(1-x)t^2.
from mpmath import mp, mpf, beta, gamma, pi, sqrt, sin, cos, findroot
from mpmath.calculus.quadrature import GaussLegendre
import sympy as sp
mp.dps = 45
G = [(mpf(x), mpf(w)) for x, w in GaussLegendre(mp).calc_nodes(5, 170)]
P = lambda c, y: sum((mpf(x)*y**n for n, x in enumerate(c)), mpf(0))
der = lambda c: [n*x for n, x in enumerate(c)][1:] or [0]
def add(*cs): n = max(map(len, cs)); return [sum((mpf(c[k]) for c in cs if k < len(c)), mpf(0)) for k in range(n)]
sc = lambda s, c: [s*mpf(x) for x in c]
def mul(u, v):
    w = [mpf(0)]*(len(u)+len(v)-1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): w[i+j] += mpf(x)*mpf(y)
    return w
class Body:
    def __init__(s, H): s.H, s.H1, s.H2 = H, der(H), der(der(H))
    def p(s, y): return P(s.H, y)-y*P(s.H1, y)
    def q(s, y): return s.p(y)+(1-y*y)*P(s.H2, y)
    def X(s, y): return y*P(s.H, y)+(1-y*y)*P(s.H1, y)
def slice_(B, x, tau, d, kind=0):             # kind 0: volume of the slice; kind 1: the integral whose zero is the critical point
    m = mpf(d-2)/2; N = lambda y: x*(1-y*y)*B.p(y)**2-(1-x)*(tau-B.X(y))**2; z = sqrt(x)
    yp = findroot(N, (z, z*mpf('1.001')), solver='secant', tol=mpf(10)**-80, verify=False); ym = findroot(N, (-z, -z*mpf('1.001')), solver='secant', tol=mpf(10)**-80, verify=False)
    c, h, s = (yp+ym)/2, (yp-ym)/2, mpf(0)
    for g, w in G:
        ph = pi/2*g; cs = cos(ph); y = c+h*sin(ph); v = N(y)/cs**2
        s += w*(cs**(d-1)*v**m if kind == 0 else cs**(d-3)*v**(m-1)*(tau-B.X(y)))*B.q(y)
    return s*h*pi/2*(pi**m/gamma(m+1)*x**(mpf(1-d)/2) if kind == 0 else 1)
def maximal(B, x, d): return slice_(B, x, findroot(lambda t: slice_(B, x, t, d, 1), (mpf(0), mpf(10)**-6), solver='secant', tol=mpf(10)**-60, verify=False), d)
def projection(B, x, d):                      # K|u^perp: support function z -> H(sqrt(x) z) in R^(d-1)
    r = sqrt(x); s = mpf(0)
    for g, w in G:
        ph = pi/2*g; z = sin(ph); y = r*z; h = P(B.H, y); h1 = r*P(B.H1, y); h2 = x*P(B.H2, y); p = h-z*h1; q = p+(1-z*z)*h2
        s += w*pi/2*cos(ph)**(d-3)*h*p**(d-3)*q
    return s*(d-2)*pi**(mpf(d-2)/2)/gamma(mpf(d)/2)/(d-1)     # |S^(d-3)|/(d-1)
print('Curated by Paata Ivanisvili\n'); eps = mpf(10)**-6
a, b, e = [[mpf(c)/10 for c in v] for v in ([0, 7, 0, -11, 0, 4, 0, 6], [0, -3, 0, 8, 0, 5, 0, -9], [2, 0, -5, 0, 9, 0, 3])]
for d in (3, 4, 5, 6, 7):
    m = mpf(d-2)/2; kap = pi**m/gamma(m+1); half = add(sc(eps/2, a), sc(eps/2, b)); hal2 = add(sc(eps/2, b), sc(-eps/2, a))
    B1, B2 = Body(add([1], half, sc(eps**2, e))), Body(add([1], hal2)); a1, b1 = der(a), der(b)
    va, vb = add(a, sc(-1, mul([0, 1], a1))), add(b, sc(-1, mul([0, 1], b1))); F = sc(-mpf(d-2)/2, mul(va, vb))
    eP = [c/(1-n) if n != 1 else mpf(0) for n, c in enumerate(F)]; B3 = Body(add([1], half, sc(eps**2, eP)))
    for x in (mpf('.35'), mpf('.8')):
        z = sqrt(x); wt = lambda f: sum(w*pi/2*cos(pi/2*g)**(d-3)*f(z*sin(pi/2*g)) for g, w in G)
        predA = 2*m*kap*wt(lambda y: P(e, y)+m*P(a, y)*P(b, y)-(1-y*y)*P(a1, y)*P(b1, y)/2)
        A = (slice_(B1, x, mpf(0), d)-slice_(B2, x, mpf(0), d))/eps**2
        M = (maximal(B1, x, d)-maximal(B2, x, d))/eps**2
        J = lambda f: x**(m-mpf(1)/2)*wt(lambda y: P(f, y))
        den = 2*m*kap*(1-x)*x**(mpf(1-d)/2)*x*x**(m-mpf(1)/2)*beta(mpf(1)/2, m)                 # -d^2A_1/dtau^2 at tau = 0
        predMA = (2*m*kap*x**(mpf(3-d)/2)*(1-x))**2*J(a1)*J(b1)/den/2
        Pr = (projection(B3, x, d)-projection(B2, x, d))/eps**2
        print('d=%d x=%.2f  A: %s  predicted %s | M-A: %s  predicted %s | P with e from (4.1): %s' % (d, float(x), mp.nstr(A, 11), mp.nstr(predA, 11), mp.nstr(M-A, 11), mp.nstr(predMA, 11), mp.nstr(Pr, 2)), flush=True)
y, D, t, xx = sp.symbols('y d t x', positive=True); f, g = sp.Function('f')(y), sp.Function('g')(y)
w = f.diff(y)*g.diff(y); es = (1-y**2)*w/2-(D-2)*f*g/2
res = es-y*es.diff(y)+(D-2)/2*(f-y*f.diff(y))*(g-y*g.diff(y))
print('(S) identity (4.4):', sp.simplify(sp.expand(2*res-((1+(D-1)*y**2)*w-y*(1-y**2)*w.diff(y)))) == 0, '; solution:', sp.simplify(sp.log(y*(1-y**2)**(-D/2)).diff(y)-(1+(D-1)*y**2)/(y*(1-y**2))) == 0)
print('(B) ball:', sp.expand(xx*(1-y**2)-(1-xx)*(t-y)**2-(xx-(y-(1-xx)*t)**2-xx*(1-xx)*t**2)) == 0)
