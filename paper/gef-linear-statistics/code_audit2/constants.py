# Curated by Paata Ivanisvili
# Paper audit 2, gef-linear-statistics: recomputation of the numerical statements and elementary inequalities, independent of code/check_formulas.py
from mpmath import mp, mpf, log, pi, euler, loggamma, gamma, gammainc, zeta, quad, exp, inf, sqrt, polylog, e, binomial, nsum, barnesg
import numpy as np
mp.dps = 40
print('Curated by Paata Ivanisvili\n')
print('(log 2pi - 1 - gamma)/pi = %s,   (log 2pi - gamma)/pi = %s,   difference to q(-2/pi) = 1/pi: %s' % tuple(mp.nstr(v, 12) for v in ((log(2*pi)-1-euler)/pi, (log(2*pi)-euler)/pi, (log(2*pi)-euler)/pi-1/pi)))
# Sigma_N exactly: log Sigma_N = N log N + N(log 2pi - 1) + o(N)
for N in (50, 400, 3200):
    S = 2*log(barnesg(N+1)) if N <= 50 else None
    lf = [loggamma(k+1) for k in range(N)]
    tot = -(N-1)*log(pi)+sum(lf)+mpf(N)**2/2+lf[N-1]
    for k in range(N-1):
        a = N-N*log(N)+lf[k]+log(gammainc(k+1, 0, N, regularized=True)); b = (k+1-N)*log(mpf(N))-log(mpf(N-1-k))
        tot += log(pi)+log(exp(a-max(a, b))+exp(b-max(a, b)))+max(a, b)
    r = tot-N*log(mpf(N))-N*(log(2*pi)-1)
    print('N=%5d: (log Sigma_N - N log N - N(log 2pi-1))/N = %s, divided by sqrt(N): %s' % (N, mp.nstr(r/N, 6), mp.nstr(r/sqrt(N), 6)))
# second derivatives at 0: p''(0) = Var density = pi zeta(3)/4, q''(0) = pi/4; sigma^2 = p''(0)/(4 pi^2) = zeta(3)/(16 pi)
v = quad(lambda t: pi*polylog(2, exp(-t))/4, [0, 1, 10, 60])
print("int Cov(U(0),U(z)) dA = %s = pi zeta(3)/4 = %s;  /(4 pi^2) = %s = zeta(3)/(16 pi) = %s;  q''(0) = pi/4 = %s" % tuple(mp.nstr(x, 10) for x in (v, pi*zeta(3)/4, v/(4*pi**2), zeta(3)/(16*pi), pi/4)))
# E|xi|^s etc.
print('E log|xi| = %s (= -gamma/2 = %s)' % (mp.nstr(quad(lambda t: log(t)/2*exp(-t), [0, 1, inf]), 10), mp.nstr(-euler/2, 10)))
xs = np.linspace(0, 12, 2401); worst = -1
for x in xs:
    t = np.linspace(0, x/2+9, 6001); f = 2*t*np.exp(x*t-t*t); I = np.sum((f[1:]+f[:-1])/2)*(t[1]-t[0]); worst = max(worst, I/(2*np.exp(x*x/2)))
print('E exp(x|xi|) / (2 exp(x^2/2)): largest value on [0,12] = %.4f (must be <= 1)' % worst)
b2 = np.linspace(1, 60, 60000); print('sup |b|^2 exp(-|b|^2/4) = %.4f (<= 2, Lemma 2.2(b))' % (b2*np.exp(-b2/4)).max())
print('Lemma 2.4: sum_{m != 0} q^{|m|^2} / (5q) at a=9: %.4f (<= 1);  5 exp(-9/2) = %.4f (< 1/10);  4 log 10 = %.4f (>= 9)' % ((sum(np.exp(-4.5*(i*i+j*j)) for i in range(-9, 10) for j in range(-9, 10))-1)/(5*np.exp(-4.5)), 5*np.exp(-4.5), 4*np.log(10)))
print('Lemma 2.3(b): mu*2pi = %.3f, constants pi = %.3f <= 4, 1/(2pi) = %.3f <= 1' % (.5, np.pi, 1/(2*np.pi)))
# mean of |z-w|^{-2 sigma} over the circle: Gamma(1-2s)/Gamma(1-s)^2 <= 1 + C s^2
print('circle mean at |w|=|z|: (value-1)/sigma^2 for sigma = 0.01, 0.1, 0.25: ', [mp.nstr((gamma(1-2*s)/gamma(1-s)**2-1)/s**2, 6) for s in (mpf('0.01'), mpf('0.1'), mpf('0.25'))])
print('E(g/(k+1))^{+-1/2}, sup over k: ', mp.nstr(max(gamma(k+mpf(3)/2)/gamma(k+1)/sqrt(k+1) for k in range(200)), 6), mp.nstr(max(gamma(k+mpf(1)/2)/gamma(k+1)*sqrt(k+1) for k in range(200)), 6))
x = np.linspace(-.5, .5, 2001); x = x[np.abs(x) > 1e-3]; from math import lgamma
print('(log Gamma(1+x)+gamma x)/x^2 on |x|<=1/2: max %.4f' % max((lgamma(1+t)+0.5772156649015329*t)/t**2 for t in x))
s = np.linspace(1e-6, 60, 400001); tau = 1+np.pi*s/2; q = (tau*np.log(tau)-tau+1)/np.pi; ok = q >= s/4*np.log(2+s); print('q(s) >= (s/4) log(2+s) for all s in [%.2f, 60]: %s' % (s[np.where(~ok)[0][-1]+1] if (~ok).any() else 0, ok[np.where(~ok)[0][-1]+1:].all() if (~ok).any() else True))
