# Independent check of the second-order formulas in Section 9.5 (d odd, but the formulas hold for all d).
# A(H)=S_H(x,0), B(H)=max_tau S_H(x,tau), computed from the volume formula of Lemma 2.3 only.
# Compared with:  D^2A[f,g] = int_{S cap u^perp} ( (d-2) f g - (1-y^2) f' g' ),   DA[f] = int f,
#                 D^2B[f,g] = D^2A[f,g] - L[f] L[g] / d_tau^2 S_1(x,0).
from mpmath import mp, mpf, quad, sqrt, gamma, pi, findroot, beta, sin, cos
import sys
mp.dps = 34
def pol(c):  return lambda y: sum(mpf(v)*y**k for k, v in c.items())
def dp(c):   return {k-1: mpf(v)*k for k, v in c.items() if k > 0}
def comb(*tt):
    c = {}
    for s, f in tt:
        for k, v in f.items(): c[k] = c.get(k, mpf(0))+mpf(s)*mpf(v)
    return c
def S(c, x, tau, d):
    m = mpf(d-2)/2; kap = pi**m/gamma(m+1)
    H, H1, H2 = pol(c), pol(dp(c)), pol(dp(dp(c)))
    p = lambda y: H(y)-y*H1(y); q = lambda y: p(y)+(1-y*y)*H2(y); X = lambda y: y*H(y)+(1-y*y)*H1(y)
    N = lambda y: x*(1-y*y)*p(y)**2-(1-x)*(tau-X(y))**2
    s = sqrt(x)
    yp = findroot(N, (s, s*mpf('0.99')), tol=mpf(10)**(-2*mp.dps+14)); ym = findroot(N, (-s, -s*mpf('0.99')), tol=mpf(10)**(-2*mp.dps+14))
    a, h = (yp+ym)/2, (yp-ym)/2
    f = lambda ph: max(N(a+h*sin(ph)), mpf(0))**m*q(a+h*sin(ph))*h*cos(ph)
    return kap*x**(mpf(1-d)/2)*quad(f, [-pi/2, -pi/4, 0, pi/4, pi/2])
def B(c, x, d):
    t, st = mpf(0), mpf(10)**(-8)
    for _ in range(5):
        v0, v1, v2 = S(c, x, t-st, d), S(c, x, t, d), S(c, x, t+st, d)
        dv = -((v2-v0)/(2*st))/((v2-2*v1+v0)/st**2); t += dv
        if abs(dv) < mpf(10)**(-13): break
    return S(c, x, t, d)
def sph(fun, x, d):               # integral over S^{d-1} cap u^perp of fun(<theta,e>)
    m = mpf(d-2)/2
    tot = 2*pi**(mpf(d-1)/2)/gamma(mpf(d-1)/2)
    s = sqrt(x)
    num = quad(lambda ph: fun(s*sin(ph))*cos(ph)**(2*m-1), [-pi/2, 0, pi/2]); den = quad(lambda ph: cos(ph)**(2*m-1), [-pi/2, 0, pi/2])
    return tot*num/den
one = {0: mpf(1)}
f = {3: mpf('0.7'), 5: mpf('-0.4')}; g = {3: mpf('-0.3'), 7: mpf('0.9')}; ev = {2: mpf('0.5'), 4: mpf('-0.8'), 0: mpf('0.2')}
F, G, F1, G1, EV = pol(f), pol(g), pol(dp(f)), pol(dp(g)), pol(ev)
for d in (3, 5, 7):
    m = mpf(d-2)/2; kap = pi**m/gamma(m+1)
    for x in (mpf('0.35'), mpf('0.8')):
        e = mpf(10)**(-7)
        def D2(fun):              # mixed second derivative at H=1
            return (fun(comb((1, one), (e, f), (e, g)))-fun(comb((1, one), (e, f), (-e, g)))-fun(comb((1, one), (-e, f), (e, g)))+fun(comb((1, one), (-e, f), (-e, g))))/(4*e*e)
        A2 = D2(lambda c: S(c, x, mpf(0), d)); B2 = D2(lambda c: B(c, x, d))
        A2f = sph(lambda y: (d-2)*F(y)*G(y)-(1-y*y)*F1(y)*G1(y), x, d)
        A1 = (S(comb((1, one), (e, ev)), x, mpf(0), d)-S(comb((1, one), (-e, ev)), x, mpf(0), d))/(2*e)
        A1f = sph(EV, x, d)
        L = lambda h: 2*m*kap*x**(mpf(3-d)/2)*(1-x)*quad(lambda ph: pol(dp(h))(sqrt(x)*sin(ph))*(sqrt(x)*cos(ph))**(2*m-1), [-pi/2, 0, pi/2])
        Stt = -2*(m+mpf(1)/2)*kap*x**(mpf(1-d)/2)*beta(mpf(1)/2, m+1)*x**(m+mpf(1)/2)*(1-x)
        B2f = A2f-L(f)*L(g)/Stt
        print('d=%d x=%s  DA: rel.err %s   D2A: rel.err %s   D2B: rel.err %s   (D2B-D2A=%s)' % (d, mp.nstr(x, 3), mp.nstr(abs(A1/A1f-1), 2), mp.nstr(abs(A2/A2f-1), 2), mp.nstr(abs(B2/B2f-1), 2), mp.nstr(B2f-A2f, 8)))
        sys.stdout.flush()
