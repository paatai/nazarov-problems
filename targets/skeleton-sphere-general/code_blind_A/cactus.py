"""Extension (Section 12 of the report): a cluster of N points t*zeta, q_t(zeta)=0, where q' = N prod (zeta-c_h)^{mu_h}, and q_t is q corrected
such that q_t(zeta)(1+t^2 conj(c_h) zeta)^{-N} still has a critical point of multiplicity mu_h at c_h for all h with mu_h >= 2 (linear equations).
Expected zero graph: a cactus, one empty cycle of length mu_h+1 for every h with mu_h >= 2.  Input for driver.cpp."""
import sys
from math import comb, factorial
import numpy as np


def run(name, crit, const, t, expect):
    N = 1 + sum(m for _, m in crit); d = np.array([1.0 + 0j])
    for c, m in crit:
        for _ in range(m): d = np.polymul(d, [1, -c])
    q = np.polyint(N * d); q[-1] = const; q = q[::-1]                              # ascending coefficients, monic
    rows, rhs = [], []
    for c, m in crit:
        if m < 2: continue
        g = [comb(N + l - 1, l) * (-t * t * np.conj(c)) ** l / (1 + t * t * abs(c) ** 2) ** (N + l) for l in range(m + 1)]        # Taylor coefficients of (1+t^2 cbar zeta)^{-N} at c
        for l in range(1, m + 1):                                                  # coefficient of (zeta-c)^l of q*g
            v = [sum(comb(j, i) * c ** (j - i) * g[l - i] for i in range(0, min(j, l) + 1)) for j in range(N + 1)]; rows.append(v); rhs.append(0)
    M = np.array(rows, complex); r = -M @ q; dq = np.linalg.lstsq(M[:, 1:N], r, rcond=None)[0] if len(rows) else np.zeros(N - 1)
    q = q.astype(complex); q[1:N] += dq; z = np.roots(q[::-1])
    vals = [np.angle(np.polyval(q[::-1], c)) for c, _ in crit]
    print(N); [print(f"{(t * x).real:.17g} {(t * x).imag:.17g} 1") for x in z]
    print(f"{name}: N={N}, t={t}, arguments of the critical values {np.round(vals, 3)}, size of the correction {abs(dq).max():.1e}; expected {expect}", file=sys.stderr)


run("triangle", [(0, 2)], 1, .1, "M=2 degG=(2,2,2) degK=(3,3)")
run("bow-tie", [(1, 2), (-1, 2)], 2j, .1, "M=3 degG=(4,2,2,2,2) degK=(6,3,3)")
run("bow-tie", [(1, 2), (-1, 2)], 2j, .03, "M=3 degG=(4,2,2,2,2) degK=(6,3,3)")
run("4-cycle and triangle with a common vertex", [(1, 3), (-.6 + .3j, 2)], 1.5j, .05, "M=3, cycles of length 4 and 3")
run("triangle, triangle, two more edges", [(1, 2), (-1, 2), (.2 + 1j, 1), (-1.2j, 1)], 3 + 1j, .05, "M=3, two maxima of degree 3")
run("three triangles", [(1, 2), (np.exp(2j), 2), (1.2 * np.exp(4.3j), 2)], 2 - 1j, .05, "M=4, three maxima of degree 3")
