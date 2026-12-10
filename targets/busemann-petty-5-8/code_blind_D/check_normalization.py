#!/usr/bin/env python3
"""Exact check of the two identities used in (B1): (d/dt)^k t^(k-1/2) = P_k(0) t^(-1/2), and
beta_k = int_0^1 (1-x^2)^(k-1) dx = (k-1)!/(2 P_k(0)), with P_k(x) = prod_{j<k} (x + j + 1/2)."""
import sympy as sp
t, x = sp.symbols('t x', positive=True)
for k in range(1, 8):
    Pk0 = sp.prod([sp.Rational(2 * j + 1, 2) for j in range(k)])
    d = sp.simplify(sp.diff(t ** (k - sp.Rational(1, 2)), t, k) - Pk0 * t ** sp.Rational(-1, 2))
    beta = sp.integrate((1 - x ** 2) ** (k - 1), (x, 0, 1))
    print(k, d == 0, sp.simplify(beta - sp.factorial(k - 1) / (2 * Pk0)) == 0)
