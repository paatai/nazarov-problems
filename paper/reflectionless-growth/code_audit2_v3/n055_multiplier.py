# Curated by Paata Ivanisvili
# Multiplier of the quadratic form Q_0 by two methods that do not use the Gamma formula of Lemma 14.12:
#  (A) direct quadrature of the kernel q(v,c) of (14.11) against P_l and cos(xi v);
#  (B) expansion h(v,c) = sum_n C_n^{(tau)}(c) exp(-(tau+n)|v|), projection to degree l, partial fractions in xi.
# Both are compared with the formula of Lemma 14.12(ii).
from mpmath import mp, mpf, mpc, gamma, quad, cosh, sinh, cos, sin, pi, exp, rf, factorial, nsum, inf, gegenbauer, re
mp.dps = 20
def params(d, s, ka):
    tau = mpf(s-1)/2; b = mpf(ka)/2; sig = mpf(d+1-s)/2; return tau, b, sig, tau-b
def gammaformula(d, s, ka, l, xi):
    tau, b, sig, ga = params(d, s, ka); x0 = ga/2; x = x0+mpf(l)/2; e = mpf(xi)/2
    C = pi**(mpf(d)/2)*gamma(mpf(d)/2-tau)/gamma(tau)
    z = (x0+1j*e)*gamma(x+1j*e)*gamma(x+b-1j*e)/gamma(x+sig+1j*e)/gamma(x+sig+b-1j*e)
    return 2*C/tau*re(z)
def series(d, s, ka, l, xi):
    tau, b, sig, ga = params(d, s, ka); xi = mpf(xi)
    # projection of C_n^{(tau)}, n=l+2m, onto P_l:  int_S C_n^{tau}(w.w')Y_l dw' = a_m Y_l
    area = 2*pi**(mpf(d)/2)/gamma(mpf(d)/2)
    def term(m):
        m = int(m)
        a = area*rf(tau, l+m)*rf(tau+1-mpf(d)/2, m)/(rf(mpf(d)/2, l+m)*factorial(m))
        A = tau+l+2*m
        return a*((1-A/tau)*(A-b)/((A-b)**2+xi**2)+(1+A/tau)*(A+b)/((A+b)**2+xi**2))
    return nsum(term, [0, inf])
def direct(d, s, ka, l, xi):
    tau, b, sig, ga = params(d, s, ka)
    lam = mpf(d-2)/2
    S = 2*pi**(mpf(d-1)/2)/gamma(mpf(d-1)/2)
    P1 = gegenbauer(l, lam, 1)
    def ql(v):
        def f(th):
            c = cos(th)
            Dl = 4*sinh(v/2)**2+4*sin(th/2)**2
            br = 2*cosh((1-b)*v)-2*c*cosh(b*v)
            return br*Dl**(-tau-1)*gegenbauer(l, lam, c)/P1*sin(th)**(d-2)
        return S*quad(f, [0, min(v, 1), min(4*v, 2), pi] if v < pi/4 else [0, pi/2, pi])
    return 2*quad(lambda v: ql(v)*cos(xi*v), [0, 0.05, 0.3, 1, 3, 8, 20, 60])
if __name__ == '__main__':
    mp.dps = 15
    for (d, s, ka, l, xi) in [(3, 1.5, 0.3, 0, 1.0), (4, 2.5, 1.2, 1, 2.0), (5, 2.3, 1.0, 0, 0.7), (6, 4.5, 3.0, 2, 3.0), (8, 5.0, 3.5, 0, 4.0)]:
        g = gammaformula(d, s, ka, l, xi)
        print('d=%d s=%s kappa=%s l=%d xi=%s: Gamma %s  series %s  direct %s' % (d, s, ka, l, xi, mp.nstr(g, 10), mp.nstr(series(d, s, ka, l, xi), 10), mp.nstr(direct(d, s, ka, l, xi), 10)))
    for (d, s, ka, l, xi) in [(12, 7.5, 6.0, 0, 5.0), (19, 10.5, 9.45, 0, 6.0), (19, 10.5, 9.45, 3, 6.0), (20, 11, 9.95, 0, 6.0), (20, 11, 9.95, 0, 5.0), (30, 15.5, 7.5, 0, 8.0)]:
        g = gammaformula(d, s, ka, l, xi)
        print('d=%d s=%s kappa=%s l=%d xi=%s: Gamma %s  series %s' % (d, s, ka, l, xi, mp.nstr(g, 10), mp.nstr(series(d, s, ka, l, xi), 10)))
