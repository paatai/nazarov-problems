# Curated by Paata Ivanisvili
# Hostile audit A: Theorem 5 with m = -1 (range k = 0..N-1), i.e. the extremal problem (7) of S. Denisov, Proc. AMS 144 (2016):
#   E^2 = min { ||Q||_2^2 : Q(z_l) = 1, l = 1..p, deg Q <= d },  |z_l| = 1.   Claim (same proof as Theorem 5): max over z of E^2/(2 pi) = kappa_{d,p},
#   kappa_{d,p} = max |q(0)|^2/sum_{k=0}^d |q(k)|^2 over polynomials q of degree < p = sum_{k<p} (2k+1) (d!)^2/((d-k)!(d+k+1)!)  (Gram / discrete Chebyshev)
# and Denisov's bound (8): E^2/(2 pi) <= cos(pi p/(2(d+p)))^{-2(p+d)} - 1.
import random, sys
from math import factorial, cos, pi
from fractions import Fraction as F
import t4_powersums as T
from flint import arb, acb
rng = random.Random(4)
ok = True
for p in range(1, 7):
    for d in range(p - 1, 14):
        g = sum(F((2 * k + 1) * factorial(d)**2, factorial(d - k) * factorial(d + k + 1)) for k in range(p))
        kap, _ = T.kappa_h(p, -1, d + 1)
        ok = ok and kap.contains(arb(g.numerator) / g.denominator)
print('closed form of kappa_{d,p} (p <= 6, d <= 13):', ok)
mx = 0.0
for t in range(int(sys.argv[1])):
    nd = rng.randint(1, 4); mult = [rng.choice([1, 1, 2]) for _ in range(nd)]; p = sum(mult); N = p + rng.choice([0, 1, 3, 10])
    if p < 2: continue
    sp = rng.choice([1e-3, 0.1, 1, 3.1]); z = [(T.J * arb(T.rat(rng.uniform(-1, 1) * sp, 2**40))).exp() for _ in range(nd)]
    if nd == 1: continue
    q = T.K(z, mult, -1, N) / T.kappa_h(p, -1, N)[0]
    if N == p:                 # then S_0 is the only information needed: representing vector (1,0,...,0), both values are 1
        assert abs(q - 1) < 1e-30
        continue
    assert q < 1, (z, mult, N, q)
    mx = max(mx, float(q.mid()))
print('max of E_z^2/(2 pi kappa) over random |z_l| = 1, N > p: %.9f (< 1)' % mx)
for p, d in ((2, 10), (3, 30), (5, 100), (10, 1000)):
    g = float(sum(F((2 * k + 1) * factorial(d)**2, factorial(d - k) * factorial(d + k + 1)) for k in range(p)))
    print('p=%d d=%d: exact maximum %.6f, Denisov (8) %.6f, p^2/d = %.6f' % (p, d, g, cos(pi * p / (2 * (d + p)))**(-2 * (p + d)) - 1, p * p / d))
