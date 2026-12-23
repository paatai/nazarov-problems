# Curated by Paata Ivanisvili
"""Checks for the upper bound (not used in the proof), in multiprecision:
Lemma 3 (derivatives, signs), Lemma 4 with the chosen K, the quadratic form of Lemma 6, Lemma 7, and D >= 0 (Proposition 8).
log Q is a free parameter, so astronomically large Q can be used."""
import random, sys
from mpmath import mp, mpf, log, exp, e
mp.dps = 50
c = 4/(8-e)
random.seed(3)


class Par:
    def __init__(s, c1, dl, M, a, lnQ):
        s.c1, s.dl, s.M, s.a, s.lnQ = map(mpf, (c1, dl, M, a, lnQ))
        s.rho = 2*s.M+2
        s.al = 1-1/s.M
        s.be = s.c1/3*log(4*(2*s.c1-1)/(e*s.c1))
        N = lambda r, t: t*log(1+r/t)
        mstar = min((N(r, mpf(1)/2)-N(r, mpf(4)/10))/r for r in [s.be/2+(s.rho/2-s.be/2)*mpf(i)/400 for i in range(401)])
        s.K = max(4*s.rho, 2/mstar)
        s.K1 = s.K+4+4*s.K*s.rho
        s.d1 = min(s.dl, s.be)/(4*s.rho)
        s.nu = s.a*exp(-s.lnQ)/s.lnQ
        s.ka = s.al/((1+s.dl)*(s.c1*log(1+1/s.nu)+s.K1))

    def hat(s, y): return min(y, 2*s.c1-y)
    def L(s, r, t): return s.c1*r*log(1+t/r)+s.K*t*log(1+r/t)-r*t
    def H(s, f, y): return (1+s.dl)*s.L(f+s.nu, s.hat(y))
    def X(s, r, t): return (s.c1+s.K*r/t)/(t*(1+r/t)**2)

    def D(s, f, y, mu, h):
        """f_- = f+h, f_+ = f-h"""
        fm, fp = f+h, f-h
        ym = 2*y-mu
        tau = abs(h)
        T = (y-ym)*tau+s.d1*tau**2/2
        return ((mu-1)/2*(s.nu*s.lnQ+s.al*abs(fp))+s.al*((abs(fm)+abs(fp))/2-f)
                + s.ka*(s.H(f, y)-s.H(abs(fm), ym)/2-mu*s.H(abs(fp), mpf(1))/2)-s.ka*T)


def lu(lo, hi):
    return exp(log(lo)+mpf(random.random())*(log(hi)-log(lo)))


def test(P, n):
    print('c1=%s delta=%s M=%s a=%s log Q=%s: beta=%s K=%s kappa*log Q=%s' % tuple(mp.nstr(v, 6) for v in (P.c1, P.dl, P.M, P.a, P.lnQ, P.be, P.K, P.ka*P.lnQ)))
    w3 = w4 = w6 = w7 = -mpf('inf'); wd = mpf('inf'); arg = None
    for _ in range(n):
        # Lemma 4
        y = mpf(random.uniform(.5, 1)); yp = (2*y-1)*mpf(random.random())
        if yp > 0:
            r = lu(mpf('1e-40'), P.rho/2)
            w4 = max(w4, (P.L(2*r, P.hat(yp))/2-P.L(r, P.hat(y))+(y-yp)*r)/r+P.be)
        # Lemma 6
        y = mpf(random.random()) if random.random() < .5 else lu(mpf('1e-30'), mpf(1))
        t = P.hat(y); r = lu(P.nu, P.rho) if random.random() < .5 else lu(mpf('1e-6'), P.rho)
        z = r/t; X = P.X(r, t)
        w3 = max(w3, 1-X)
        eta = lu(mpf('1e-3'), mpf('1e3'))/z
        Hff, Hyy, Hfy = -(1+P.dl)*X/z, -(1+P.dl)*z*X, (1+P.dl)*abs(X-1)
        w6 = max(w6, (y*P.d1+2*eta*(1+Hfy)+Hff+Hyy*eta**2)*z)
        # Lemma 7: kappa (H - y H_y) <= alpha r
        hz = P.c1*z*log(1+1/z)+P.K*log(1+z)
        h1 = P.c1*(log(1+1/z)-1/(1+z))+P.K/(1+z)
        Ls = hz-z*h1-r
        val = (1+P.dl)*(r*h1+(0 if y <= P.c1 else 2*P.c1*Ls))
        w7 = max(w7, P.ka*val/(P.al*r)-1)
        # Proposition 8
        y = mpf(random.uniform(.5, 1)) if random.random() < .7 else mpf(1)
        lo = max(mpf(1), 2*y-1+mpf('1e-12'))
        mu = lo+(2*y-lo)*mpf(random.random()) if random.random() < .7 else 1+(2*y-1)*lu(mpf('1e-12'), mpf(1))
        if not (1 < mu < 2*y):
            continue
        k = random.random()
        f = lu(P.nu/10, P.M) if k < .5 else (lu(P.nu/10, P.nu*mpf(10)**6) if k < .8 else lu(mpf('1e-3'), P.M))
        k = random.random()
        if k < .4: h = f*mpf(random.uniform(-1, 1))
        elif k < .7: h = f*(1-lu(mpf('1e-15'), mpf(1)))
        else: h = (f+lu(P.nu/100, min(mpf(1), 1000*f)))*random.choice([1, -1])
        d = P.D(f, y, mu, h)/(P.ka*(f+abs(h)+P.nu))
        if d < wd: wd, arg = d, (f/P.nu, y, mu, h/f)
    print('  max(1-X) = %s (<=0)   max(Lemma 4 + beta) = %s (<=0)   max quadratic form*z = %s (<=0)   Lemma 7: %s (<=0)' % tuple(mp.nstr(v, 5) for v in (w3, w4, w6, w7)))
    print('  min D/(kappa*size) = %s (>=0) at f/nu, y, mu, h/f =' % mp.nstr(wd, 6), [mp.nstr(v, 6) for v in arg])


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    test(Par('0.79', '0.25', 2, '0.5', '1e12'), n)
    test(Par('0.77', '0.1', 5, '0.1', '1e15'), n)
    test(Par('0.76', '0.05', 10, '0.01', '1e20'), n)
