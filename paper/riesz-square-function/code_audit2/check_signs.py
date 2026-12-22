# Curated by Paata Ivanisvili
"""Signs and size of the multipliers b_l (Theorem 1.2, Lemma 4.5, Section 10); 30 digits, evidence only."""
import random
from mpmath import mp, mpf, mpc

mp.dps = 30
random.seed(3)


def arg_theta(l, tau, d, s):
    e = mpf(tau) / 2
    A = lambda a: mp.im(mp.loggamma(mpc(a, e)))
    return A(mpf(l + s) / 2) + A((l + d - mpf(s)) / 2) - A(mpf(l - 1) / 2) - A(mpf(l + d + 1) / 2)


def b(l, tau, d, s):
    t, i = mpf(tau), mpc(0, 1)
    k = (mp.gamma((l + s + i * t) / 2) * mp.gamma((l - 1 - i * t) / 2)
         * mp.rgamma((l + d - s - i * t) / 2) * mp.rgamma((l + d + 1 + i * t) / 2))
    return mp.pi ** (mpf(d) / 2 - 1) * mp.gamma((d + 1 - mpf(s)) / 2) / mp.gamma((mpf(s) - 1) / 2) * t * mp.im(k)


def D(s, d):
    return mp.digamma(mpf(s) / 2) + mp.digamma((d - mpf(s)) / 2) - mp.digamma(mpf(3) / 2) - mp.digamma(mpf(d + 1) / 2)


bad = tested = 0
ext = [mp.inf, -mp.inf]
while tested < 700:
    d = random.choice([2, 3, 4, 5, 7, 9, 11, 12, 13, 16, 25, 60])
    s = mpf(1) + mpf(random.random()) * (d - 1)
    if random.random() < .3 and d >= 12:
        s = mp.findroot(lambda v: D(v, d), (mpf('3.01'), mpf(d) / 2), solver='anderson') - mpf(10) ** (-random.randint(3, 9))
    if D(s, d) > 0:
        continue
    l = random.choice([0, 0, 0, 1, 2, 3, 7, 20])
    tau = mpf(10) ** random.uniform(-4, 3)
    th = arg_theta(l, tau, d, s)
    tested += 1
    ext = [min(ext[0], th), max(ext[1], th)]
    if not (0 < th < mp.pi):
        bad += 1
print('good pairs: %d random (d,s,l,tau); violations of 0 < Theta_l < pi: %d; extremes %s, pi - %s'
      % (tested, bad, mp.nstr(ext[0], 5), mp.nstr(mp.pi - ext[1], 5)))
print('pairs that are not good, b_0(tau) at tau = 0.01:')
for d, s in ((12, 6), (12, 5.4), (13, 5), (16, 4), (20, 10), (40, 3.5)):
    print('   (%g,%d): D = %s, b_0(0.01) = %s' % (s, d, mp.nstr(D(s, d), 6), mp.nstr(b(0, 0.01, d, s), 6)))
s12 = mp.findroot(lambda v: D(v, 12), (mpf(5), mpf('5.9')), solver='anderson')
print('equality s_12 = %s: b_0(tau)/tau^4 at 0.1, 0.01, 0.001: %s' % (mp.nstr(s12, 12), [mp.nstr(b(0, t, 12, s12) / mpf(t) ** 4, 8) for t in (mpf('.1'), mpf('.01'), mpf('.001'))]))
for (l, d, s) in ((0, 5, 2.5), (1, 5, 2.5), (4, 12, 5)):
    print('size, (l,d,s) = (%d,%d,%g): b_l(tau) tau^{d+1-s} at 10^2,10^3,10^4: %s' % (l, d, s, [mp.nstr(b(l, mpf(10) ** k, d, s) * mpf(10) ** (k * (d + 1 - mpf(s))), 8) for k in (2, 3, 4)]))
w = 0
for d in (3, 4, 7, 12):
    for l in range(5):
        for tau in (mpf('.3'), mpf(2), mpf(11)):
            c = 4 * d * mp.pi ** (mpf(d) / 2 - 1) / mp.gamma(mpf(d - 2) / 2) * tau ** 2 / (((l - 1) ** 2 + tau ** 2) * ((l + d - 1) ** 2 + tau ** 2))
            w = max(w, abs(b(l, tau, d, d - 1) / c - 1))
print('Section 10, s = d-1: largest relative difference between (1.5) and the closed form:', mp.nstr(w, 3))
