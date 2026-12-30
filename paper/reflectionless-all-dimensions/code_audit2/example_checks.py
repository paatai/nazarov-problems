# Curated by Paata Ivanisvili
# Paper audit 2 of paper/reflectionless-all-dimensions: Theorem 1.6(b) for k = 1 (direct numerical principal values), Section 7.4 (exponent (s-k)/2),
# Theorem 1.3 on random positive and signed point clouds is not tested here because the kernels are singular; instead the kernel inequality is used.
from mpmath import mp, mpf, gamma, quad, inf, pi, sqrt, findroot, beta
mp.dps = 20
print('Curated by Paata Ivanisvili')
def own(s):      # p.v. int_R sgn(1-y)|1-y|^{-s} |y|^{s-1} dy
    f = lambda y: abs(y)**(s-1)
    return quad(lambda t: (f(1-t)-f(1+t))*t**(-s), [0, .25, .5, 1])+quad(lambda t: (f(1-t)-f(1+t))*t**(-s), [1, 2, 10, 100, inf])
def own_formula(s): e = (s-1)/2; return -e*pi*gamma(mpf(1)/2-e)*gamma(s/2)/(gamma(1-e)*gamma((s+1)/2))
def other(s): return 2*quad(lambda r: r**(s-1)*(1+r*r)**(-(s+1)/2), [0, 1, 10, inf])
def other_formula(s): return pi*gamma(s/2)/(sqrt(pi)*gamma((s+1)/2))
for s in (mpf('1.2'), mpf('1.42505'), mpf('1.7')): print('s=%s own %s formula %s | other %s formula %s | sum for N=2: %s' % (mp.nstr(s, 6), mp.nstr(own(s), 9), mp.nstr(own_formula(s), 9), mp.nstr(other(s), 9), mp.nstr(other_formula(s), 9), mp.nstr(own_formula(s)+other_formula(s), 6)))
s0 = findroot(lambda s: own_formula(s)+other_formula(s), 1.42); print('root for k=1, N=2:', mp.nstr(s0, 10))
# Section 7.4: c(delta,b) = coefficient of the field of y_+^b with the kernel sgn(x-y)|x-y|^{-delta}, delta = s-k; zero for b = delta/2
c = lambda de, b: beta(1-de, b+1)-gamma(1-de)*gamma(de-b-1)/gamma(-b)
for de in (mpf('.2'), mpf('.5'), mpf('.9')): print('delta=%s: coefficient at b=delta/2: %s, at b=delta/3: %s' % (mp.nstr(de, 3), mp.nstr(c(de, de/2), 5), mp.nstr(c(de, de/3), 5)))
