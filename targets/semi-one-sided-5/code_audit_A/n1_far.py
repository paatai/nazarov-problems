# Curated by Paata Ivanisvili
"""One head term, exact asymptotics of the resonance of Section 2 of the audit: K = {3}, atoms at 1 and -1, c_1 = a, M a^2 = 1 - tau/sqrt(M).
T = r'(M)/2 against its limit (2/3) sqrt(M) tau (1+tau^2)^(-3/2);  r/(2M) against (2/3)(1+tau^2)^(-1/2) (< 1: no violation of Conjecture X)."""
from mpmath import mp, mpf, sqrt, diff
mp.dps = 40
def r(M, a): d1 = -2*M*a; d2 = -2*M*(1-M*a*a); d3 = -a*(2*M-4*M**2+mpf(4)/3*M**3*a*a); return abs(d3)/sqrt(1+d1**2+d2**2)
for M in (mpf(10)**2, mpf(10)**4, mpf(10)**6, mpf(10)**8):
    for tau in (mpf('0.35'), 1/sqrt(mpf(2)), mpf(2)):
        a = sqrt((1-tau/sqrt(M))/M); T = diff(lambda m: r(m, a), M)/2; print('M = 1e%d tau = %.3f: T = %.4f, T/limit = %.4f, r/(2M) = %.4f (limit %.4f)' % (int(mp.log10(M)+mpf('.5')), tau, T, T/(mpf(2)/3*sqrt(M)*tau*(1+tau**2)**(-mpf(3)/2)), r(M, a)/2/M, mpf(2)/3/sqrt(1+tau**2)))
