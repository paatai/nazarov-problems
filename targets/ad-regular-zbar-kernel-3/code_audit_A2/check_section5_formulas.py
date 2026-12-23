# Curated by Paata Ivanisvili
# Hostile audit of constructor_A2.md: formulas quoted in Section 5 (evidence only).
#  T8  Jacobian formula of 5.3(i); T9 weight of a zero of C' of multiplicity m in the stationary phase, for m = 1..8
#  T10 smallest patterns with sum eps_i q_i^j = 0, j = 0,1,2, eps_i = +-1, integers (translation-invariant patterns)
import numpy as np
from itertools import combinations
from math import gamma as G, pi
rng = np.random.default_rng(3); e = 0
for _ in range(200):
    t, s, C, A, B = rng.normal(size=5) + 1j * rng.normal(size=5)          # A = u-gamma(t), B = u-gamma(s)
    p, q = -t * A * np.exp(t * C), np.exp(t * C); P, Q = -s * B * np.exp(s * C), np.exp(s * C)
    lhs = p * np.conj(P) - q * np.conj(Q); rhs = np.exp(t * C + np.conj(s * C)) * (t * np.conj(s) * A * np.conj(B) - 1)
    e = max(e, abs(lhs - rhs) / (1 + abs(rhs)))
print('T8 Jacobian formula, max relative error %.1e' % e)
print('T9 weights int exp(i Im z^(m+1)) dA, m = 1..8:', [round(2 * pi / (m + 1) * 2 ** (2 / (m + 1) - 1) * G(1 / (m + 1)) / G(1 - 1 / (m + 1)), 3) for m in range(1, 9)])
for k in (2, 3, 4):
    sols = [(a, b) for a in combinations(range(8), k) for b in combinations(range(8), k) if a < b and not set(a) & set(b) and all(sum(x ** j for x in a) == sum(x ** j for x in b) for j in (1, 2))]
    print('T10 %d + %d points in {0..7}: %d patterns%s' % (k, k, len(sols), ', e.g. %s / %s' % sols[0] if sols else ''))
