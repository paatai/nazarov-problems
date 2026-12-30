# Curated by Paata Ivanisvili
"""own proof of C(K)<1.32 (n=66..76), <1.35 (n=65): (2.4) of SYSTEM.md. The pairs (xi,lam) are proved for every n by exact root isolation of a polynomial of degree n."""
import sys
from consts import *
def pair_ok(xi, lam, m):
    """lam(y-1)+(1-xi)^2+kap(y^-m-1)/m-y^-5(1-xi y^3)^2>=0 for y>0; times y^m: polynomial with a double root at 1"""
    ka = lam+5*(1-xi)**2+6*xi*(1-xi); y = fmpq_poly([0, 1]); p = lam*(y-1)*y**m+(1-xi)**2*y**m+ka*(1-y**m)/m-y**(m-5)*(1-xi*y**3)**2
    g, rem = divmod(p, (y-1)**2); assert all(rem[i] == 0 for i in range(2))
    for z, k in g.numer().complex_roots():
        if z.imag.contains(0) and not bool(z.real < 0): return False
    return g(fmpq(1)) > 0 and g(fmpq(2)) > 0 and g(fmpq(1, 2)) > 0
def l0(n, C):
    """lower bound of l_0(C): (1-kv)^{n-1} with integral Y0; a larger k gives a smaller second moment/mass quotient, so k is rounded DOWN"""
    N = arb(n); Y0 = kap_ratio2(n).sqrt()/2/C; I = lambda k: (1-(1-k)**n)/(N*k); a, b = arb(0.001), arb(1)
    for _ in range(80):
        m = arb(((a+b)/2).mid())
        if bool(I(m) > Y0): a = m
        else: b = m
    k = a; assert bool(I(k) > Y0); e = 1-k          # int_0^1 v^2(1-kv)^{n-1}dv with w=1-kv: k^-3 int_e^1 (1-w)^2 w^{n-1} dw
    J = ((1-e**n)/N-2*(1-e**(n+1))/(N+1)+(1-e**(n+2))/(N+2))/k**3; return low((I(k)/((N+2)*J)).sqrt())
def bound_C(n, C, ns=160, na=120):
    N = arb(n); an = hi(a_max(n)); m = n-1; prs = []
    for x in (100, 98, 96, 94, 92, 90, 88, 86, 84, 82, 80, 77, 74, 71):
        xi = fmpq(x, 100); a, b = 1, 400
        while b-a > 1:
            c = (a+b)//2
            if pair_ok(xi, fmpq(c, 200), m): b = c
            else: a = c
        assert pair_ok(xi, fmpq(b, 200), m); prs.append((arb(xi), arb(fmpq(b, 200))))
    L0 = l0(n, C); S = hi((an/(N-1)).exp()); p = (N+4)/5; gam = (lnbeta(arb(1)/2, (N-1)/2)-lnbeta(arb(1)/2, (N-2)/2)).exp()
    Bq = ((lnbeta(arb(5)/2, (N-1-3*p)/2)-lnbeta(arb(1)/2, (N-1)/2))/p).exp(); worst = arb(0)
    for i in range(ns):
        s0 = 1+(S-1)*i/ns; s1 = 1+(S-1)*(i+1)/ns; Al = exp(N*s0.log()-an); Al = low(Al) if bool(Al > 1) else arb(1)
        if bool(Al > s1): continue
        for j in range(na):
            A0 = Al+(s1-Al)*j/na; A1 = Al+(s1-Al)*(j+1)/na; La = mn(*[la*(A1-1)+(1-xi)**2 for xi, la in prs]); T = A1*s1**4
            d2 = 8*(N+1)*T/(N*(N+2)*(N+3))*La; D4 = 6*(N+1)*T/(N*(N+2)*(N+3)); G = gam*(-1+(N-r('4.5'))*(1/N+d2)+(3*N/2-arb(51)/8)*exp((1-1/p)*D4.log())*Bq); V = N*(N+2)*d2/(2*(N-1)**2)+G/(4*(N+2))
            rr = 1/(s0*L0)**2-1; rr = rr if bool(rr > 0) else arb(0); worst = mx(worst, (1+V)/(C*A0)+(rr*(G+V)).sqrt())
    return worst
for n in range(int(sys.argv[1]), int(sys.argv[2])+1):
    w = bound_C(n, CAPC(n)); print('n=%d: C<%s %s, largest right side %.6f' % (n, CAPC(n).str(4, radius=False), 'PROVED' if bool(w < 1) else 'FAILED', float(w)), flush=True)
