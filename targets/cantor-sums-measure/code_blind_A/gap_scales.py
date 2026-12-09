#!/usr/bin/env python3
"""Exact: the pairs (n,m) with rho_{n,m} = b^m/a^n in (a*tau_b, 1-2a) (Proposition G); for each, S(1) misses
a^n * (a + rho, min(1-a, rho(1-b)/b)).  List the first few, with the location of that gap of S(1)."""
from fractions import Fraction as Fr

a = Fr(1413, 5000); b = Fr(751, 2000)
lo = a * b / (1 - 2 * b); hi = 1 - 2 * a
print(f'window (a*tau_b, 1-2a) = ({float(lo):.6f}, {float(hi):.6f})')
found = []
for n in range(1, 400):
    an = a ** n
    for m in range(1, 600):
        r = b ** m / an
        if r < lo:
            break
        if lo < r < hi:
            g0 = an * (a + r); g1 = an * min(1 - a, r * (1 - b) / b)
            found.append((n, m, r, g0, g1))
print(f'pairs with n < 400: {len(found)}')
for n, m, r, g0, g1 in found[:6]:
    print(f'  n={n} m={m} rho={float(r):.6f}  gap of S(1) near 0: ({float(g0):.4e}, {float(g1):.4e})')
