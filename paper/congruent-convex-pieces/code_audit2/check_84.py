# Curated by Paata Ivanisvili
"""Paper audit 2: arithmetic of Sections 8.3 and 8.4 for n = p and n = 2p, by enumeration for primes 5 <= p < 200."""
from math import gcd, isqrt
from fractions import Fraction as F
P = [p for p in range(5, 200) if all(p % q for q in range(2, isqrt(p)+1))]
for p in P:
    for n in (p, 2*p):
        for N in range(1, n+1):
            if (N-n) % 2: continue
            # 8.4, theta = 80: N^2 (x-y) = 3n (x+y); a non-trivial relation has sum |delta| = 2(x+|y|)|j|
            r = F(3*n, N*N); x, y = 1+r, 1-r; q = x/y if y else None; assert y != 0; x, y = abs(q.numerator), q.denominator*(1 if q > 0 else -1)
            assert N*N*(x-y) == 3*n*(x+y) and gcd(x, y) == 1 and x > abs(y) and 2*(x+abs(y)) > n, (p, n, N)
            # 8.3, trapezoid 60, 60, 120, 120: lambda = 2n, r = N^2-n > 0, L = 2nN = X r + X' lambda with X, X' >= 0, X+X' <= n
            if N % p and N*N > n:
                rr = N*N-n; S = [X for X in range(n+1) if (2*n*N-X*rr) >= 0 and (2*n*N-X*rr) % (2*n) == 0 and X+(2*n*N-X*rr)//(2*n) <= n]; assert set(S) <= {0, n}, (p, n, N, S)
        # 8.4, theta = 30, 90, dependent case: 3n (x^2-y^2) is a square, x, y coprime, x > |y|: then y != 0 and x+|y| >= n
        for x in range(1, n):
            for y in range(0, min(x, n-x)):                              # |y|
                c = 3*n*(x*x-y*y); assert gcd(x, y) > 1 or isqrt(c)**2 != c, (p, n, x, y)
print('8.3: every side of the triangle contains 0 or n bases; 8.4: only trivial relations are short enough; primes', P[0], '...', P[-1], ': ok')
