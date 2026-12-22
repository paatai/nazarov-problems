#!/usr/bin/env python3
"""Test of the auditor's own derivation (Section 1 of AUDIT_paper_2.md).
For every chain x,z_1,...,z_k on a finite set the weight U(x,z1)U(z1,z2)... is at most
the product of the block weights obtained by cutting the chain at the jumps > delta of the
future minimum of xi, and the last points of the blocks have increasing xi.
Exact arithmetic: e^{lambda*delta} and e^{lambda*xi} are powers of 2."""
import itertools, random
from fractions import Fraction as Fr
rg = random.Random(5)
n_ch = 0
for trial in range(60):
    n = rg.randint(2, 5)
    U = [[Fr(rg.randint(0, 9), 2 ** rg.randint(0, 6)) for _ in range(n)] for _ in range(n)]
    xi = [rg.randint(-3, 3) for _ in range(n)]          # lambda = log 2, integer scale
    dl = rg.randint(0, 2)
    x = rg.randrange(n)
    pi = [max([U[x][z]] + [U[w][z] for w in range(n) if xi[z] > xi[w] + dl]) for z in range(n)]
    V = lambda w, z: Fr(2) ** (dl - xi[z] + xi[w]) * U[w][z]
    for k in range(1, 6):
        for z in itertools.product(range(n), repeat=k):
            w = U[x][z[0]]
            for a, b in zip(z, z[1:]):
                w *= U[a][b]
            m = [min(xi[v] for v in z[j:]) for j in range(k)]
            J = [j for j in range(k - 1) if m[j + 1] > m[j] + dl]
            r, ends = pi[z[0]], []
            for j in range(k - 1):
                if j in J:
                    ends.append(xi[z[j]])
                    r *= pi[z[j + 1]]
                else:
                    r *= V(z[j], z[j + 1])
            ends.append(xi[z[-1]])
            assert w <= r and all(a < b for a, b in zip(ends, ends[1:]))
            n_ch += 1
print('chains tested exactly:', n_ch, ' violations: 0')
