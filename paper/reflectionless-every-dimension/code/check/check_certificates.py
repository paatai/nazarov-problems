# Curated by Paata Ivanisvili
# Numerical check of the certificates with the formulas of the paper (Sections 5 to 8), written from the text of the paper only.  Not rigorous: 30 digits, no error bounds.
# Usage: python3 check_certificates.py <folder with cert_a.txt ... cert_d.txt, B2_*.txt, B3_*.txt>
import sys, random
import numpy as np
from mpmath import mp, mpf, sqrt, quad, log, exp, cos, sin, pi
mp.dps = 30; D = sys.argv[1]; random.seed(5)
class Cert:
    def __init__(c, name, s):
        L = [l.split() for l in open('%s/%s.txt' % (D, name)).read().splitlines()[1:] if l.strip()]; L = [[mpf(x) for x in l] for l in L]
        c.name, c.s = name, s; c.sm, c.hw = L[0]; c.p = (s+1)/2; c.q = (3-s)/2; c.n0 = s-1; c.l = (3*s-4)/2; c.A = name.startswith('cert')
        assert abs(s-c.sm) <= c.hw*(1+mpf(10)**-20)
        if c.A: c.T0, ka, c.wT, c.h0, c.r, c.wa = L[1]; i = 2; c.g = (1, 2*c.q); c.ka = (ka, mpf(0)); c.lam, c.de = c.q, mpf(0)
        else: c.g = tuple(L[1][:2]); c.ka = tuple(L[1][2:4]); c.T0, c.wT, c.h0, c.r, c.wa = L[2]; i = 3; c.lam, c.de = 2-s, 1-s
        n = int(L[i][0]); f = 1/(2*c.q) if c.A else 1; c.k3 = [(C*f, a, t) for C, a, t in L[i+1:i+1+n]]; i += 1+n; N = int(L[i][0]); c.R = []
        for ce, dx, b, w in L[i+1:i+1+N]:
            z = ce+dx; n2 = z*z+b
            if ce == 0: w *= n2**(-((mpf(3)/2 if c.A else mpf(1)/2) if n2 < 1 else 1)*(s-c.sm)/2)
            c.R.append((z, b, w))
        c.nf = len(c.R); c.as_ = 2*c.lam-2*c.de-s/2; c.al = s+2-(4-s)+2*c.lam
        if c.wa: c.R += [(mpf(0), (c.h0*c.r**i)**2, c.wa*(c.h0*c.r**i)**c.as_) for i in range(150)]
        c.R = [(z, b, w, (z-1)**2+b, z*z+b, c.k(z, b)) for z, b, w in c.R]
    def k(c, y1, r2): return sum(C*((y1-a)**2+r2+t)**-c.lam for C, a, t in c.k3)
    def K0(c, X, T, D2): p, q = c.p, c.q; return (X**-p-T**-p)*(X-T)/(4*D2**(q+1))+p/(4*q)*(X**-p+T**-p)/D2**q-c.n0/(4*q)*(X**-p*T**-q+T**-p*X**-q)
    def tail0(c, X): q, p, T0 = c.q, c.p, c.T0; return (T0**(q-1)*(X**-q-(X+T0)**-q)-T0*X**-p*(T0**-q-(X+T0)**-q))/(2*q)
    def tail1(c, ky, n2, X): return quad(lambda t: (ky+c.k(mpf(1), t))/2*(n2*(1+t))**(c.de/2)*(X+t)**-c.lam, [0, min(X, c.T0/2), c.T0])
    def pot(c, y1, r2):
        X = (y1-1)**2+r2; W = y1*y1+r2; ky = c.k(y1, r2); a = mpf(0)
        for z, b, w, T, n2, kz in c.R: D2 = (y1-z)**2+r2+b; a += w*(c.K0(X, T, D2)+(ky+kz)/2*(W*n2)**(c.de/2)*D2**-c.lam)
        return a+c.wT*(c.tail0(X)+c.tail1(ky, W, X))
    def S(c, y1, r2):
        X = (y1-1)**2+r2; W = y1*y1+r2; G0 = c.n0*(W**(c.l/2)-1)*X**-c.p; ks = W**((c.l-c.al)/2)*c.k(y1/W, r2/W**2)
        return 2*c.pot(y1, r2)-c.g[0]*G0-c.g[1]*ks-c.ka[0]*X**-c.q/(2*c.q)-c.ka[1]*W**(c.de/2)*X**-c.lam
    def L1(c): return c.wT/c.q*c.T0**(c.q-1)-c.n0/(2*c.q)*sum(w*T**-c.p for z, b, w, T, n2, kz in c.R)-c.ka[0]/(2*c.q)
    def Li(c): return sum(w*kz*n2**(c.de/2) for z, b, w, T, n2, kz in c.R)+c.wT*quad(lambda t: c.k(1, t)*(1+t)**(c.de/2), [0, c.T0])-c.ka[0]/(2*c.q)-c.ka[1]
    def L0(c):
        k0 = c.k(0, 0); return sum(w*(k0+kz)*n2**((c.de-2*c.lam)/2) for z, b, w, T, n2, kz in c.R)+c.wT*quad(lambda t: (k0+c.k(1, t))*(1+t)**((c.de-2*c.lam)/2), [0, c.T0])-c.ka[1]
    def Lp(c, y1, r2):
        W = y1*y1+r2; a = mpf(0); k0 = c.k(0, 0); q, p = c.q, c.p
        for i in range(-150, 200):
            h = c.h0*c.r**i; D2 = W+h*h; o = 2*k0*(W*h*h)**(c.de/2)*D2**-c.lam
            if c.A: o += p/q*D2**-q-2*p*y1*y1*D2**(-q-1)
            a += h**c.as_*o
        return c.wa*W**(c.s/4)*a-c.g[1]*sum(C for C, a, t in c.k3)
def energy(a, b):
    # the double sum over the rings in extended precision (80 bits) with numpy, the terms with the tail at e_1 with mpmath
    ld = lambda c, k: np.array([np.longdouble(mp.nstr(r[k], 25)) for r in c.R]); L = lambda x: np.longdouble(mp.nstr(x, 25)); q, p, n0, lam, de = L(a.q), L(a.p), L(a.n0), L(a.lam), L(a.de)
    (z, h, w, T, n2, k), (z1, h1, w1, T1, m2, k1) = [[ld(c, i)[(slice(None), None) if c is a and u == 0 else (None, slice(None))] for i in range(6)] for u, c in enumerate((a, b))]
    D2 = (z-z1)**2+h+h1; K0 = (T**-p-T1**-p)*(T-T1)/(4*D2**(q+1))+p/(4*q)*(T**-p+T1**-p)/D2**q-n0/(4*q)*(T**-p*T1**-q+T1**-p*T**-q)
    e = mpf(repr(np.sum(w*w1*(K0+(k+k1)/2*(n2*m2)**(de/2)*D2**-lam))).split("'")[1]) if 'longdouble' in repr(np.longdouble(1)) else mpf(str(np.sum(w*w1*(K0+(k+k1)/2*(n2*m2)**(de/2)*D2**-lam))))
    for u, v in ((a, b), (b, a)): e += v.wT*sum(w*(u.tail0(T)+(u.k(1, a.T0/2)+kz)/2*n2**(u.de/2)*((T+a.T0)**(1-u.lam)-T**(1-u.lam))/(1-u.lam)) for z, h, w, T, n2, kz in u.R)
    q = a.q; E0 = (3-2**(2-q))/(2*q*(1-q)); l = a.lam; T0 = a.T0; J = T0**(2-l)*(2**(2-l)-2)/((1-l)*(2-l)); return e+a.wT*b.wT*(E0+a.k(1, 0)*J)
def points(c):
    P = []
    for lo, hi, ce in ((-34, -1, 1), (-40, -1, 0), (0, 27, 0)):
        for i in range(NP): R = mpf(2)**random.uniform(lo, hi); th = random.uniform(0, 3.14159265); P.append((ce+R*cos(th), (R*sin(th))**2, ce, R))
    return P
NP = int(sys.argv[2]) if len(sys.argv) > 2 else 6; mp.dps = 30
for names, ss in ((['cert_a'], '1.335'), (['cert_d'], '1.3712'), (['B2_0', 'B2_a', 'B2_b', 'B2_i'], '1.3712'), (['B3_0', 'B3_a', 'B3_b', 'B3_i'], '1.4012')):
    s = mpf(ss); C = [Cert(n, s) for n in names]
    for c in C:
        mn = {}
        for y1, r2, ce, R in points(c):
            W = y1*y1+r2; X = (y1-1)**2+r2; N = X**c.q if ce == 1 or R > 1 else (W**(s/4) if c.wa else W**(-c.de/2)); v = N*c.S(y1, r2); key = 'near e1' if ce == 1 else ('near 0' if R < .5 else 'large'); mn[key] = min(mn.get(key, v), v)
        e = mpf(10)**-12; end = [e**(2*c.q)*c.S(1+e*mpf('0.6'), (e*mpf('0.8'))**2), (1/e)**(2*c.q)*c.S(-mpf('0.6')/e, (mpf('0.8')/e)**2)]; y = (e*mpf('0.6'), (e*mpf('0.8'))**2); end.append(e**(s/2 if c.wa else -c.de)*c.S(*y))
        lim = [c.L1(), c.Li(), min(c.Lp(R*cos(t), (R*sin(t))**2) for R in [c.r**(mpf(i)/8) for i in range(8)] for t in [mpf(j)*pi/8 for j in range(9)]) if c.wa else c.L0()]
        print('%s s=%s  L_1 %s  L_inf %s  at 0 %s | S at 1e-12, 1e12, 1e-12: %s | min of N S at random points %s' % (c.name, ss, *[mp.nstr(v, 6) for v in lim], ' '.join(mp.nstr(v, 6) for v in end[:2]+[end[2]]), {k: mp.nstr(v, 4) for k, v in mn.items()}), flush=True)
        if c.wa: print('      L(y) at the same point near 0:', mp.nstr(c.Lp(*y), 8), 'against', mp.nstr(end[2], 8), flush=True)
    for i in range(len(C)):
        for j in (i, i+1):
            if j < len(C): a, b = C[i], C[j]; print('   M_%d%d = %s' % (i, j, mp.nstr((a.ka[0]*b.g[0]+a.ka[1]*b.g[1]+b.ka[0]*a.g[0]+b.ka[1]*a.g[1])/2-energy(a, b), 8)), flush=True)
    mp.dps = 30
