# Curated by Paata Ivanisvili
# Paper audit 1: the symbol of the linearization (Lemma 4.1) with Bessel functions; the numbers xi_0 of Remark 8.1; the two applications
# of Poisson's formula in Proposition 4.2 (i), (ii); E(xi_0,zeta) > 0 for zeta != pi. Floating point (25 digits), a test, not a proof.
from mpmath import mp, mpf, pi, sqrt, gamma, besselk, sin, cos, zeta, nsum, diff, findroot, nstr, fsum
mp.dps = 25
def phi(x, v, s): v = abs(v); return 2*sqrt(pi)/((s-1)*gamma((s-1)/2))*(x/(2*v))**((s-2)/2)*besselk((2-s)/2, x*v)
def c1(s): return sqrt(pi)*gamma(s/2)/gamma((s+1)/2)
def c2(s): return pi/(gamma(1+s)*sin(pi*s/2))
def Cs(s): return pi*2**(3-s)*gamma((3-s)/2)/gamma((s-1)/2)/(s-1)          # Fourier transform of U in the plane
def E(x, z, s): return c2(s)*x**s+2*nsum(lambda m: diff(lambda v: phi(x, v, s), m, 2)*cos(z*m), [1, 25], method='d')-2*(s-1)*c1(s)*zeta(s)
def T(x, z, s): return x*(2*gamma(2-s)*sin(pi*(s-1)/2)/(s-1)*x**(s-2)+2*nsum(lambda m: phi(x, m, s)*cos(z*m), [1, 25], method='d'))
def Z(x, k, q, N=300):  # sum over all integers n of y^k (x^2+y^2)^(-q), y = (2n+1) pi, k = 0 or 2: direct sum, integral of the tail by its series, Euler-Maclaurin
    f = lambda n: ((2*n+1)*pi)**k*(x*x+((2*n+1)*pi)**2)**(-q); y = (2*N+3)*pi
    I = (y**(k+1-2*q)/(2*q-k-1)-q*x*x*y**(k-1-2*q)/(2*q-k+1))/(2*pi)
    return fsum(f(n) for n in range(-N-1, N+1))+2*(I+f(N+1)/2-diff(f, N+1)/12)
for sd, claimed in ((-.9, 2.3111), (-.7, 2.1094), (-.5, 1.8582), (-.3, 1.5175), (-.1, .9430)):
    s = mpf(2)+mpf(str(sd)); r = findroot(lambda x: E(x, pi, s), claimed)
    print('s-d =', sd, ' xi_0 =', nstr(r, 7), '(paper: %.4f)' % claimed, ' E(xi_0, 0.8 pi) =', nstr(E(r, .8*pi, s), 5), ' E(xi_0, 0) =', nstr(E(r, 0, s), 5))
for s in (mpf('1.1'), mpf('1.5'), mpf('1.9')):
    for x in (mpf('.7'), mpf(2)):
        h = mpf('1e-6'); p = Z(x, 0, (3-s)/2); q = Z(x, 2, (5-s)/2)
        print('s =', nstr(s, 3), 'xi =', nstr(x, 3), ' T(xi,pi):', nstr(T(x, pi, s), 11), '=', nstr(x*Cs(s)*p, 11), '  dE/dxi(xi,pi):', nstr((E(x+h, pi, s)-E(x-h, pi, s))/(2*h), 9), '=', nstr((3-s)*Cs(s)*x*q, 9))
