# Curated by Paata Ivanisvili
# Numerical check of Lemma 7.6 for exponents with epsilon > 0 (Section 7.1): S_j(y) near e_1, near infinity and near 0 against L_1, L_infinity, L(y), L_0,
# and S_j > 0 at random points.  Not rigorous.  Usage: python3 check_exponents.py <folder data> <epsilon> <number of random points in each of three regions>
import sys, random
from mpmath import mp, mpf, quad, exp, cos, sin, pi, linspace, inf
mp.dps = 25; D, eps, NP = sys.argv[1], mpf(sys.argv[2]), int(sys.argv[3]); random.seed(11)
class Cert:
    def __init__(c, name, s):
        L = [[mpf(x) for x in l.split()] for l in open('%s/%s.txt' % (D, name)).read().splitlines()[1:] if l.strip()]
        c.s = s; c.sm = L[0][0]; c.s1 = 4-s-eps; c.l = (3*s-4)/2+eps; c.q = (c.s1-1)/2; c.p = (s+1)/2; c.n0 = c.p-c.q; c.A = name.startswith('cert')
        if c.A: c.T0, ka, c.wT, c.h0, c.r, c.wa = L[1]; i = 2; c.g = (1, 2*c.q); c.ka = (ka, mpf(0)); c.lam = c.q
        else: c.g = tuple(L[1][:2]); c.ka = tuple(L[1][2:4]); c.T0, c.wT, c.h0, c.r, c.wa = L[2]; i = 3; c.lam = 2-s
        c.de = 2*c.lam-2*c.q; c.al = s+2-c.s1+2*c.lam; c.j0 = s+2-c.s1-c.l; c.as_ = 2*c.lam-2*c.de-c.j0; c.b = (c.p+c.q)/2-1
        assert 2 < c.s1 < 4-s and 3*s < s+c.s1+2*c.l < 2+2*s and max(c.s1-2, s-1-c.l) < 2*c.lam <= c.s1-1 and c.as_ > c.q and c.as_+c.de > c.lam and c.j0+c.de > 0
        q0 = (3-s)/2; n = int(L[i][0]); f = 1/(2*q0) if c.A else 1; c.k3 = [(C*f, a, t) for C, a, t in L[i+1:i+1+n]]; i += 1+n; N = int(L[i][0]); c.R = []
        for ce, dx, b, w in L[i+1:i+1+N]:
            z = ce+dx; n2 = z*z+b
            if ce == 0: w *= n2**(-((mpf(3)/2 if c.A else mpf(1)/2) if n2 < 1 else 1)*(s-c.sm)/2)
            c.R.append((z, b, w))
        if c.wa: c.R += [(mpf(0), (c.h0*c.r**i)**2, c.wa*(c.h0*c.r**i)**c.as_) for i in range(150)]
        c.R = [(z, b, w, (z-1)**2+b, z*z+b, c.k(z, b)) for z, b, w in c.R]
    def k(c, y1, r2): return sum(C*((y1-a)**2+r2+t)**-c.lam for C, a, t in c.k3)
    def K0(c, X, T, D2): p, q = c.p, c.q; return (X**-p-T**-p)*(X-T)/(4*D2**(q+1))+p/(4*q)*(X**-p+T**-p)/D2**q-c.n0/(4*q)*(X**-p*T**-q+T**-p*X**-q)
    def tail0(c, X):
        f = lambda t: c.K0(X, c.T0*exp(t), X+c.T0*exp(t))*exp(t*c.b)*c.T0*exp(t); w = 90/c.n0
        return -quad(f, linspace(0, w, 40)) if X < c.T0 else quad(f, linspace(-w, 0, 40))
    def tail1(c, ky, n2, X): return quad(lambda t: (ky+c.k(mpf(1), t))/2*(n2*(1+t))**(c.de/2)*(X+t)**-c.lam*(t/c.T0)**c.b, [0, min(X, c.T0/2), c.T0])
    def S(c, y1, r2):
        X = (y1-1)**2+r2; W = y1*y1+r2; ky = c.k(y1, r2); a = mpf(0)
        for z, b, w, T, n2, kz in c.R: D2 = (y1-z)**2+r2+b; a += w*(c.K0(X, T, D2)+(ky+kz)/2*(W*n2)**(c.de/2)*D2**-c.lam)
        a += c.wT*(c.tail0(X)+c.tail1(ky, W, X)); G0 = c.n0*(W**(c.l/2)-1)*X**-c.p; ks = W**((c.l-c.al)/2)*c.k(y1/W, r2/W**2)
        return 2*a-c.g[0]*G0-c.g[1]*ks-c.ka[0]*X**-c.q/(2*c.q)-c.ka[1]*W**(c.de/2)*X**-c.lam
    def L1(c): return c.wT/c.q*c.T0**(1-c.p)-c.n0/(2*c.q)*sum(w*T**-c.p for z, b, w, T, n2, kz in c.R)-c.ka[0]/(2*c.q)
    def Li(c): return sum(w*kz*n2**(c.de/2) for z, b, w, T, n2, kz in c.R)+c.wT*quad(lambda t: c.k(1, t)*(1+t)**(c.de/2)*(t/c.T0)**c.b, [0, c.T0])-c.ka[0]/(2*c.q)-c.ka[1]
    def L0(c):
        k0 = c.k(0, 0); return sum(w*(k0+kz)*n2**((c.de-2*c.lam)/2) for z, b, w, T, n2, kz in c.R)+c.wT*quad(lambda t: (k0+c.k(1, t))*(1+t)**((c.de-2*c.lam)/2)*(t/c.T0)**c.b, [0, c.T0])-c.ka[1]
    def Lp(c, y1, r2):
        W = y1*y1+r2; a = mpf(0); k0 = c.k(0, 0); q, p = c.q, c.p
        for i in range(-200, 260):
            h = c.h0*c.r**i; D2 = W+h*h; o = 2*k0*(W*h*h)**(c.de/2)*D2**-c.lam
            if c.A: o += p/q*D2**-q-2*p*y1*y1*D2**(-q-1)
            a += h**c.as_*o
        return c.wa*W**(c.j0/2)*a-c.g[1]*sum(C for C, a, t in c.k3)
S6 = lambda v: mp.nstr(v, 7)
for name, ss in (('cert_a', '1.3333333333'), ('cert_d', '1.3712'), ('B2_a', '1.3712'), ('B3_0', '1.4012'), ('B3_a', '1.4012'), ('B3_b', '1.4012'), ('B3_i', '1.4012')):
    c = Cert(name, mpf(ss)); e = mpf(10)**-14; near = e**(2*c.q)*c.S(1+e*mpf('0.6'), (e*mpf('0.8'))**2); far = (1/e)**(2*c.q)*c.S(-mpf('0.6')/e, (mpf('0.8')/e)**2); y = (e*mpf('0.6'), (e*mpf('0.8'))**2); zero = e**(c.j0 if c.wa else -c.de)*c.S(*y)
    mp.dps = 50; e2 = mpf(10)**-26; c2 = Cert(name, mpf(ss)); near2 = e2**(2*c2.q)*c2.S(1+e2*mpf('0.6'), (e2*mpf('0.8'))**2); mp.dps = 25
    mn = []
    for lo, hi, ce in ((-34, -1, 1), (-40, -1, 0), (0, 27, 0)):
        for i in range(NP):
            R = mpf(2)**random.uniform(lo, hi); th = random.uniform(0, 3.14159265); y1, r2 = ce+R*cos(th), (R*sin(th))**2; W = y1*y1+r2; X = (y1-1)**2+r2; mn.append((X**c.q if ce == 1 or R > 1 else (W**(c.j0/2) if c.wa else W**(-c.de/2)))*c.S(y1, r2))
    print('%s s=%s eps=%s: near e_1 (distance 1e-14, 1e-26) %s, %s, L_1 %s | far %s, L_inf %s | near 0 %s, %s %s | smallest of N S at %d random points %s' % (name, ss, sys.argv[2], S6(near), S6(near2), S6(c.L1()), S6(far), S6(c.Li()), S6(zero), 'L(y)' if c.wa else 'L_0', S6(c.Lp(*y) if c.wa else c.L0()), 3*NP, S6(min(mn))), flush=True)
