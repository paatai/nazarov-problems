"""Numbers in the proof of Theorem 2 (exact integers / 30 digits)."""
from mpmath import mp, mpf, log, pi, exp, quad, sin, gamma, sqrt, binomial, findroot
mp.dps = 30
g = 1+2*log(2)
print("gamma = 1+2log2 =", mp.nstr(g, 8), "< 2.4:", g < 2.4)
ok = True
for N in range(1, 200):
    n2 = binomial(4*N, 2*N)/mpf(2)**(4*N)
    ok &= n2 >= mpf(1)/(4*N+1)
    if N >= 3: ok &= 4*N*log(2*pi)+log(4*N+1) <= 3*N*N and log(2)+g*(N+1) <= 4*N
print("norm >= 1/(4N+1); (6.1) for N>=3; log(2/nu) <= 4N for N>=3:", bool(ok), "; (6.1)-condition at N=1,2:", [bool(4*N*log(2*pi)+log(4*N+1) <= 3*N*N) for N in (1, 2)])
for N in (1, 2, 5): print("  N=%d ||f_N||^2 exact %s, by quadrature %s" % (N, mp.nstr(binomial(4*N, 2*N)/mpf(2)**(4*N), 10), mp.nstr(quad(lambda x: sin(2*pi*x)**(4*N), [0, .25, .5, .75, 1]), 10)))
# integral in the proof of (a)
for p in (1, 1.5, 3, 8):
    c = mpf('.7'); I = quad(lambda l: p*l**(p-1)*2*exp(-c*sqrt(l)), [0, 1, 10, 100, 1000, mp.inf]); R = 2*gamma(2*p+1)*c**(-2*p)
    print("  p=%s: integral %s, 2 Gamma(2p+1) c^{-2p} = %s, bound 2(2p/c)^{2p}: %s" % (p, mp.nstr(I, 10), mp.nstr(R, 10), bool(R <= 2*(2*p/c)**(2*p))))
print("  (log u)^p <= p^p u^2 for u>=1: max of the quotient = (1/(2e))^p < 1")
print("  Prop. 3.1: sqrt(15/16)-1/4 =", mp.nstr(sqrt(mpf(15)/16)-mpf(1)/4, 8), ">= 1/sqrt2 =", mp.nstr(1/sqrt(2), 8))
