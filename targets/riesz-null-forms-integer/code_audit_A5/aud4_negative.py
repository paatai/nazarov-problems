"""(1) The function bh(tau,C) of aud3_quadrature.py against B_0 = V L evaluated in 260-digit arithmetic.
(2) Multipliers of B_0 (order 15) that are negative in high dimension, and those of I_1 B_0 (order 14) for the same d, l, tau."""
from aud3_quadrature import *
mp.mp.dps = 260
def B0(t, Cc):
    P, Q = mp.exp(t), mp.exp(-t); R = P+Q-Cc; s = mp.mpf(0)
    for (u, v), b in beta.items():
        q = mp.mpf(b.numerator)/b.denominator
        for a, bb, sg in ((u-H, v-H, 1), (v-H, u-H, -1)):
            c = 1-u-v; s += sg*q*((a-bb)*P**a*Q**bb*R**c+c*(P-Q)*P**a*Q**bb*R**(c-1))
    return s
for tau, Cc in ((1.0, 0.3), (3.0, -1.2), (2.0, 1.1)):
    hh = mp.mpf(1)/20; Cm = mp.mpf(Cc); val = hh*(B0(mp.mpf(0), Cm)+2*sum(B0(k*hh, Cm)*mp.cos(tau*k*hh) for k in range(1, 700)))
    print('bh(%.1f,%.1f): from the kernel in 260 digits %s, double precision %.12f' % (tau, Cc, mp.nstr(val, 13), bh(tau, np.array([Cc]))[0]))
mp.mp.dps = 30
print('    d   l   tau   I_1B_0: quadrature     (2.1)-(2.2)      | B_0: quadrature       (2.8)')
for d, l, tau in ((240, 3, .2), (600, 3, .2), (600, 4, .2)):
    rq, rs = mp.mpf(quad(d, 0, tau)), series(d, 0, tau, KK=30)
    q, z = mp.mpf(quad(d, l, tau))/rq, series(d, l, tau, KK=30)/rs; q15, z15 = mp.mpf(quad(d, l, tau, True))/rq, series(d, l, tau, True, KK=40)/rs
    print('%5d %3d %5.2f   %s  %s | %s  %s' % (d, l, tau, mp.nstr(q, 8), mp.nstr(z, 8), mp.nstr(q15, 8), mp.nstr(z15, 8)))
print('(all numbers divided by the multiplier of I_1B_0 with l=0, same d and tau)')
