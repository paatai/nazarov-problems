#!/usr/bin/env python3
"""Exact arithmetic facts used in R2, R3, R5 (integers / Fractions only)."""
from fractions import Fraction as Fr


def factor(n):
    out = []; p = 2
    while p * p <= n:
        while n % p == 0:
            out.append(p); n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


a = Fr(1413, 5000); b = Fr(751, 2000); d = Fr(1, 10 ** 7)
print('factorizations:', {k: factor(k) for k in (1413, 5000, 751, 2000)})
print('751 prime:', factor(751) == [751])


def tau(r):
    return r / (1 - 2 * r)


for name, (x, y) in {'centre': (a, b), 'box corner (a+d,b+d)': (a + d, b + d)}.items():
    tt = tau(x) * tau(y)
    print(f'{name}: tau_a*tau_b = {tt} = {float(tt):.9f} < 1: {tt < 1}')
print('tau_a*tau_b increasing in a and b (tau(r)=r/(1-2r) increasing on (0,1/2)), so max over the box is at the corner')
print('a-d > 1/4:', a - d > Fr(1, 4), ' b-d > 1/4:', b - d > Fr(1, 4), ' (d_r > 1/2 iff r > 1/4)')
print('a+d < 1/2, b+d < 1/2:', a + d < Fr(1, 2), b + d < Fr(1, 2))
ba = b / a
print(f'b/a = {ba} = {float(ba):.9f};  1 < b/a <= 2: {1 < ba <= 2};  box max (b+d)/(a-d) = {float((b + d) / (a - d)):.9f} <= 2: {(b + d) / (a - d) <= 2}')
# non-resonance: a^p = b^q (p,q>=1) would give 1413^p * 2000^q = 751^q * 5000^p; 751 divides the right side only.
print('751 divides 1413:', 1413 % 751 == 0, ' 751 divides 2000:', 2000 % 751 == 0)
