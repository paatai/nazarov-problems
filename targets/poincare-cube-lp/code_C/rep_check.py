# Check of the identity behind the representation (constructor_C.md Lemma 1.1):
#   int_0^inf (1-e^{-v}) v^{-1-b} dv = Gamma(1-b)/b,  0<b<1,
# by splitting at v=1: the part on [0,1] is the series sum_{k>=1} (-1)^{k+1}/(k! (k-b)).
import mpmath as mp
mp.mp.dps = 30
for b in [mp.mpf('0.75'), mp.mpf('0.9'), mp.mpf('0.975'), mp.mpf('0.9995')]:
    I0 = mp.nsum(lambda k: (-1)**(k+1)/(mp.factorial(k)*(k-b)), [1, mp.inf])
    I1 = mp.quad(lambda v: (1-mp.e**(-v))*v**(-1-b), [1, 10, 100, mp.inf])
    print('b=%s  lhs=%s  Gamma(1-b)/b=%s' % (b, mp.nstr(I0+I1, 20), mp.nstr(mp.gamma(1-b)/b, 20)))
