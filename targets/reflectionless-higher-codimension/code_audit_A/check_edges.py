"""Sanity test of Theorem 6 on sets with an edge (evidence only).

Sigma = k half-planes of dimension n with a common edge V = R^{n-1}, at equal angles in the plane V^perp = R^2
(d = n+1), constant density.  The boundary modulo 2 is [V] for odd k and 0 for even k; H^{n-1}(S cap B) < infinity,
S = V for k > 2.  Theorem 6 says: not reflectionless for k > 2.  Integration over V reduces the force at distance t
from V to the planar kernel x/|x|^2 times c_n = int_{R^{n-1}} (1+|y|^2)^{-(n+1)/2} dy, and
    sum_j 1/(t - s w^j) = k t^{k-1}/(t^k - s^k),  w = exp(2 pi i/k),  p.v. int_0^infty k t^{k-1} ds/(t^k-s^k) = pi cot(pi/k).
So the force is radial, equal to c_n pi cot(pi/k); it vanishes only for k = 2.
"""
import numpy as np
from scipy.integrate import quad

for k in range(2, 9):
    # p.v. on (0,2) by symmetrization around s = 1, then the tail
    f = lambda s: k / (1 - s ** k)
    pv = quad(lambda h: f(1 + h) + f(1 - h), 1e-9, 1, limit=400)[0]
    tail = quad(f, 2, np.inf)[0]
    print(f"k={k}: p.v. = {pv + tail:+.6f}   pi cot(pi/k) = {np.pi / np.tan(np.pi / k):+.6f}")
