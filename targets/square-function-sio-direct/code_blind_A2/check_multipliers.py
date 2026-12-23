# Curated by Paata Ivanisvili
# Numerical check of Lemma 3.1: tau*Im k_l(tau) >= c min(1,tau^2)(1+l+tau)^{-N}, N = d+3-s, and the asymptotic formula
# Im log k_l ~ (d+1-s)(s+1)/4 * tau/(2|z|^2), z=(l+i tau)/2.
from mpmath import mp, loggamma, mpc, exp, im
mp.dps = 25
def logk(l, t, s, d):
    return (loggamma(mpc(l + s, t)/2) + loggamma(mpc(l - 1, -t)/2) - loggamma(mpc(l + d - s, -t)/2) - loggamma(mpc(l + d + 1, t)/2))
for s, d in ((2, 3), (1.5, 2), (2.5, 4), (5, 11), (6, 12)):
    N = d + 3 - s; worst = (1e99, None)
    for l in list(range(0, 13)) + [20, 50, 200]:
        for t in (1e-3, 1e-2, .1, .3, 1, 2, 4, 8, 16, 32, 64, 200):
            v = t*im(exp(logk(l, t, s, d)))*(1 + l + t)**N/min(1, t*t)
            if v < worst[0]: worst = (v, (l, t))
    z2 = (60**2 + 80**2)/4
    ratio = im(logk(60, 80, s, d)) / ((d + 1 - s)*(s + 1)/4*80/(2*z2))
    r0 = im(logk(200, .5, s, d)) / ((d + 1 - s)*(s + 1)/4*.5/(2*(200**2 + .25)/4))
    print('(s,d)=(%s,%s): min of normalised b_l = %s at (l,tau)=%s ; asymptotic ratios %s %s' % (s, d, mp.nstr(worst[0], 5), worst[1], mp.nstr(ratio, 6), mp.nstr(r0, 6)))
