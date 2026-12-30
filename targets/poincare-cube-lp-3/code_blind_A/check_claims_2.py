# Curated by Paata Ivanisvili
"""N207, statements A, claims 2 and 2': rigorous evaluation. Usage: check_claims_2.py iv|arb|lib
iv : own Taylor quadrature, interval arithmetic (mpmath.iv, 128 bits)
arb: own Taylor quadrature, ball arithmetic (python-flint, 128 bits)
lib: the integrator of the ball arithmetic library (complex balls), as a cross-check
"""
import sys
from fractions import Fraction as Q
MODE = sys.argv[1]; J = 18                       # Taylor order of the remainder term (even)
M0, X1 = 40, 12                                  # head [0,2^-M0], tail [X1,oo)
if MODE == "iv":
    from mpmath import iv; iv.prec = 128
    num = lambda x: iv.mpf(Q(x).numerator)/iv.mpf(Q(x).denominator)
    hull = lambda u, v: iv.mpf([min(u.a, v.a), max(u.b, v.b)])
    exp, log, PI = iv.exp, iv.log, iv.pi
    lo, hi = (lambda x: x.a), (lambda x: x.b)
else:
    import flint; from flint import arb, acb, fmpq; flint.ctx.prec = 128
    num = lambda x: arb(fmpq(Q(x).numerator, Q(x).denominator))
    hull = lambda u, v: u.union(v)
    exp, log, PI = (lambda x: x.exp()), (lambda x: x.log()), arb.pi()
    lo, hi = (lambda x: x.lower()), (lambda x: x.upper())
C0 = exp(log(2/PI)/2)                            # sqrt(2/pi)

class Phi:                                       # phi' = (1+ax)^-k (1+bx) on [0,oo)
    def __init__(s, a, k, b): s.a, s.k, s.b = Q(a), Q(k), Q(b)
    def value(s, x):                             # phi at a thin x >= 0, closed form
        a, k, b = s.a, s.k, s.b; L = log(1+num(a)*x)
        W = (1-exp(num(1-k)*L))/num(a*(k-1)); U = (1-exp(num(2-k)*L))/num(a*(k-2))
        return num(b/a)*U+num(1-b/a)*W

def linpow(x, a, s, n):                          # Taylor coefficients of (1+a(x+t))^s
    A0 = 1+num(a)*x; r = num(a)/A0; y = [exp(num(s)*log(A0))]
    for i in range(1, n+1): y.append(y[-1]*r*num(s-(i-1))/i)
    return y
def conv(y, e):
    r = []
    for m in range(len(y)):
        t = num(0)
        for i in range(m+1): t += y[i]*e[m-i]
        r.append(t)
    return r
def powser(A, p, n):                             # A(t)^p, A[0] > 0
    y = [exp(num(p)*log(A[0]))]
    for m in range(1, n+1):
        t = num(0)
        for i in range(1, m+1): t += num(i*p-(m-i))*A[i]*y[m-i]
        y.append(t/(m*A[0]))
    return y
def gauss(x, n):                                 # exp(-(x+t)^2/2)
    y = [exp(-x*x/2)]; y.append(-x*y[0])
    for i in range(2, n+1): y.append((-x*y[i-1]-y[i-2])/i)
    return y
def coeffs(F, p, kind, x, phi0, n):              # Taylor coefficients of the integrand at x
    if kind == "N":                              # phi'^p = (1+ax)^(-kp) (1+bx)^p
        y = conv(linpow(x, F.a, -F.k*p, n), linpow(x, F.b, p, n))
    else:
        g = conv(linpow(x, F.a, -F.k, n), [1+num(F.b)*x, num(F.b)]+[num(0)]*(n-1))
        y = powser([phi0]+[g[i-1]/i for i in range(1, n+1)], p, n)
    return conv(y, gauss(x, n))
def panels():
    P = [Q(1, 2**M0)]
    for m in range(M0, 0, -1): P += [Q(4+i, 4*2**m) for i in range(1, 5)]
    while P[-1] < X1: P.append(P[-1]+Q(1, 8))
    return P
def integral(F, p, kind):                        # encloses int |phi'|^p dgamma (N), int |phi|^p dgamma (D)
    P = panels(); S = num(0)
    for u, v in zip(P, P[1:]):
        c, r = (u+v)/2, (v-u)/2; R = num(r)
        a = coeffs(F, p, kind, num(c), F.value(num(c)), J-1)
        for j in range(0, J, 2): S += 2*a[j]*R**(j+1)/(j+1)
        wide = coeffs(F, p, kind, hull(num(u), num(v)), hull(F.value(num(u)), F.value(num(v))), J)
        S += 2*wide[J]*R**(J+1)/(J+1)
    h0 = num(P[0]); head = h0 if kind == "N" else h0*h0/2
    S += hull(num(0), head)+hull(num(0), exp(num(-Q(X1**2, 2)))/X1)
    return C0*S
def libintegral(F, p, kind):
    a, k, b, pp = [acb(num(t)) for t in (F.a, F.k, F.b, Q(p))]
    def f(z, an):
        L = (1+a*z).log(analytic=an)
        if kind == "N": B = (-k*L).exp()*(1+b*z)
        else: B = (b/a)*(1-((2-k)*L).exp())/(a*(k-2))+(1-b/a)*(1-((1-k)*L).exp())/(a*(k-1))
        return (pp*B.log(analytic=an)-z*z/2).exp()
    P = [Q(1, 2**m) for m in range(M0, -1, -1)]+[Q(2), Q(4), Q(8), Q(12)]; S = num(0)
    for u, v in zip(P, P[1:]): S += acb.integral(f, acb(num(u)), acb(num(v))).real
    h0 = num(P[0]); head = h0 if kind == "N" else h0*h0/2
    return C0*(S+hull(num(0), head)+hull(num(0), exp(num(-Q(X1**2, 2)))/X1))

def show(n, x): print("  %-34s in [%.15g, %.15g] width %.1e" % (n, float(lo(x)), float(hi(x)), float(hi(x-lo(x)))), flush=True)
I = libintegral if MODE == "lib" else integral
CASES = [("claim 2 ", Phi(Q(2686, 10000), Q(2326, 100), 0), Q(2231, 2000)),
         ("claim 2'", Phi(Q(8384, 10000), Q(11642, 1000), Q(43845, 10000)), Q(44623, 40000))]
for name, F, P in CASES:
    assert F.k > 2 and F.a*F.k >= F.b            # gives 0 < phi' <= 1 on [0,oo)
    P2 = Q(6, 5); print(name, "arithmetic", MODE, " P =", P, " P2 =", P2)
    N1, NP, DP, D2 = I(F, Q(1), "N"), I(F, P, "N"), I(F, P, "D"), I(F, P2, "D")
    for n, x in (("N(1)", N1), ("N(P)", NP), ("D(P)", DP), ("D(P2)", D2)): show(n, x)
    A = DP-NP; B = DP+num((P-1)/(P2-P))*(DP-D2)-N1
    show("(A) D(P)-N(P)", A); show("(B) D(P)+(P-1)(D(P)-D(P2))/(P2-P)-N(1)", B)
    print("  RESULT:", "both > 0, PROVED" if lo(A) > 0 and lo(B) > 0 else "NOT DECIDED", flush=True)
