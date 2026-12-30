# Curated by Paata Ivanisvili
# Hostile audit, s = 2 (N055): formula (7) for one spherical harmonic at a time in closed form, bounds (8), (9), kernel identity of Step 4.
# nu = P_l(y) exp(-|y|^2) dy with a harmonic polynomial P_l: p = P_l(y) g(|y|), g by a confluent hypergeometric function, and only the terms with this l occur.
from mpmath import mp, mpf, mpc, gamma, pi, hyp1f1, rf, quad, inf, arg, loggamma, im, exp, log, sin
mp.dps = 20
print('Curated by Paata Ivanisvili')
def beta_l(l, d, s, xi):
    C1 = pi**(mpf(d)/2)*gamma((d+1-s)/2)/gamma((s-1)/2); z = mpc(0, xi)
    k = gamma((l+s+z)/2)*gamma((l-1-z)/2)/(gamma((l+d-s-z)/2)*gamma((l+d+1+z)/2)); return C1*xi*im(k)/(2*pi*(s-1))
def direct(l, d, s):
    a = s-1; c = pi**(mpf(d)/2)*gamma((d-a)/2)/gamma(mpf(d)/2)*rf(a/2, l)/rf(mpf(d)/2, l)/(1-s)
    g = lambda r: c*hyp1f1(a/2+l, mpf(d)/2+l, -r*r); dg = lambda r: -2*r*c*(a/2+l)/(mpf(d)/2+l)*hyp1f1(a/2+l+1, mpf(d)/2+l+1, -r*r)
    return quad(lambda r: ((l-1)*g(r)+r*dg(r)+(g(0) if l == 0 else 0))*r**(2*l-s+d-2)*exp(-r*r), [0, .01, .1, .5, 1, 2, 4, 8])
def spectral(l, d, s): return 2*quad(lambda x: beta_l(l, d, s, x)*abs(gamma((l+d-s+mpc(0, x))/2))**2/4, [1e-9, .1, 1, 3, 8, 20, 60])
for l, d, s in ((0, 4, '1.6'), (0, 4, '1.95'), (0, 4, '2'), (1, 4, '1.95'), (1, 5, '2'), (2, 4, '1.95'), (3, 6, '2'), (0, 4, '3'), (1, 7, '2.9')):
    s = mpf(s); A, B = direct(l, d, s), spectral(l, d, s); print('(7) l=%d d=%d sigma=%s: direct %s, sum of squares %s, quotient-1 = %s' % (l, d, mp.nstr(s, 4), mp.nstr(A, 12), mp.nstr(B, 12), mp.nstr(A/B-1, 3)))
# (8): 0 < Theta_l < pi, with the continuous branch; (9): beta_0 >= c min(xi^2, |xi|^-d)
def A(a, eta):            # continuous branch from a > 0
    if a > 0: return im(loggamma(mpc(a, eta)))
    return A(a+1, eta)-arg(mpc(a, eta))
lo, hi, low = 9, 0, {}
for d in (3, 4, 5, 8, 20, 60):
    for s in ('1.2', '1.5', '1.9', '2', '2.5', '3'):
        s = mpf(s)
        if s >= d: continue
        for l in (0, 1, 2, 5, 20):
            for e in (1e-3, .03, .3, 1, 3, 10, 100, 1000):
                e = mpf(e); T = A((l+s)/2, e)+A((l+d-s)/2, e)-A(mpf(l-1)/2, e)-A(mpf(l+d+1)/2, e); lo, hi = min(lo, T), max(hi, T)
                assert pi-T >= A(mpf(l+3)/2, e)-A((l+s)/2, e)+A(mpf(l+d+1)/2, e)-A((l+d-s)/2, e)-mpf(10)**-12
        for x in (1e-3, .01, .1, .5, 1, 2, 5, 10, 20): low[d] = min(low.get(d, 1e99), beta_l(0, d, s, mpf(x))/min(mpf(x)**2, mpf(x)**(-d)))
print('(8): min Theta = %s, max Theta - pi = %s' % (mp.nstr(lo, 5), mp.nstr(hi-pi, 5))); print('(9): lower bounds of beta_0/min(xi^2,xi^-d):', {d: mp.nstr(v, 4) for d, v in low.items()})
