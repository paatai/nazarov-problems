# Curated by Paata Ivanisvili
"""Floating-point tests (no certificates): Prop. 2.2(i),(ii) on l_p balls, closed formulas.
Cone measure of B_p^n: x = g/|g|_p, g iid ~ exp(-|t|^p);  det Hess(|x|_p^2/2) = (p-1)^{n-1} prod |x_i|^{p-2} on the sphere."""
from mpmath import mp, mpf, gamma, loggamma, digamma, log, pi, e
mp.dps = 30
def a_and_J(n, p):
    p = mpf(p); lV = n*log(2*gamma(1+1/p)) - loggamma(1+n/p) - (n*log(pi)/2 - loggamma(mpf(n)/2+1))
    C = n*gamma(3/p)/gamma(1/p)*mp.exp(loggamma(n/p)-loggamma((n+2)/p))
    a = n*log(C)/2 - lV
    ld = (n-1)*log(p-1) + (p-2)*n*(digamma(1/p)-digamma(n/p))/p
    return a, 2*a - n*log(C) - ld          # J = -2 log V - E log det, and log V = n log(C)/2 - a
print("n, p, a/n, J/a  (claims: a <= .18934 n, J >= 5 a)")
worst = (99, None); wa = (0, None)
for n in (2, 3, 4, 5, 8, 12, 20, 50, 100, 475, 2000):
    for p in ("1.02 1.05 1.1 1.2 1.3 1.5 1.7 1.9 1.99 1.999 2.001 2.01 2.1 2.3 2.6 3 3.5 4 5 6 8 12 20 50 200").split():
        a, J = a_and_J(n, p); r = J/a
        if r < worst[0]: worst = (r, (n, p))
        if a/n > wa[0]: wa = (a/n, (n, p))
    print(n, [(p, mp.nstr(a_and_J(n, p)[0]/n, 5), mp.nstr(a_and_J(n, p)[1]/a_and_J(n, p)[0], 6)) for p in ('1.1', '1.5', '1.99', '2.01', '3', '6', '50')])
print("smallest J/a:", mp.nstr(worst[0], 8), "at", worst[1], "; largest a/n:", mp.nstr(wa[0], 8), "at", wa[1])
# limit p -> 2: expansion of J/a
for n in (2, 3, 10, 100, 1000):
    a, J = a_and_J(n, mpf('2.0000001')); print("p->2, n=%d: J/a -> %s" % (n, mp.nstr(J/a, 8)))
