"""Proposition 6 in exact arithmetic."""
from fractions import Fraction as Q
import random
random.seed(6)
r = lambda n: 2**(n+4)*n*n
s = Q(1, 4)
for n in range(1, 400): s += Q((2*r(n)+1)*n*n, r(n)**2)
tail = 3*Q(1, 2**(400+3))                                                  # sum_{n>=400} 3 n^2/r_n = 3 * 2^-(403)
print('sum a_j^2 (n<400) + bound of the tail = %.12f <= 7/16: %s; the text\'s bound 1/4+3*sum 2^{-n-4} = %s' % (float(s+tail), s+tail <= Q(7, 16), Q(1, 4)+3*Q(1, 16)))
print('sum over l of |x*_{n,l}(1,0)|^2 for n=1,2,3: %s (the sum over n diverges: no Bessel inequality)' % [float(sum(Q(l*l, r(n)**2) for l in range(-r(n), r(n)+1))) for n in (1, 2, 3)])
# (i)
ok = all(2+Q(l, r(n)) >= 1 for n in range(1, 5) for l in range(-r(n), r(n)+1)); print('(i) F=(1,2,...,2,0,...): all values >= 1 for n<=4: %s, norm 2' % ok)
# (ii): for |x_n| < |t|, |t| <= n, |t| >= 1/2 some l violates |t l/r_n + x_n| >= n/r_n
bad = 0; tests = 0; worst = Q(0)
for n in range(1, 60):
    for _ in range(300):
        t = Q(random.randint(2**20, n*2**21), 2**21)*random.choice([1, -1])          # 1/2 <= |t| <= n
        x = t*Q(random.randint(-2**30+1, 2**30-1), 2**30)
        if random.random() < .2: x = abs(t)*(1-Q(1, 2**40))*random.choice([1, -1])
        v = -x*r(n)/t; l = round(v); assert abs(l) <= r(n); val = abs(t*Q(l, r(n))+x); tests += 1; bad += not (val < Q(n, r(n))); worst = max(worst, val/Q(n, r(n)))
print('(ii) %d exact tests with 1/2<=|t|<=n, |x_n|<|t|: %d without a violated index; largest value of |t l/r_n+x_n|/e_n = %.4f (the text: <= 1/2)' % (tests, bad, float(worst)))
