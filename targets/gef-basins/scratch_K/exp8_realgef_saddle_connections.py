"""Experiment 8: saddle-saddle connections for the REAL-coefficient GEF (sanity check for C2).

For real f the real axis is invariant under the gradient flow.  On the real axis the critical points of
U|_R alternate: local minima (= 2D saddles with q>1, descending direction vertical) and local maxima
(2D maxima if -1<q<1, 2D saddles with q<-1, whose descending directions are horizontal).
A real interval between a q>1 saddle and an adjacent q<-1 saddle (no zero in between) is a gradient
curve joining two saddles: a saddle connection, and an open condition among real-symmetric f.
Counts such adjacencies to show C2 fails with positive probability without complex perturbations.
"""
import sys
import numpy as np
from gefpoly import Poly

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
NS = int(sys.argv[2]) if len(sys.argv) > 2 else 200
N, X = 160, 3.5
rng = np.random.default_rng(seed)
tot = dict(samples=0, dips=0, real_saddles_qlt=0, maxima=0, connections=0)
for it in range(NS):
    P = Poly(rng.standard_normal(N).astype(complex))
    crit = P.real_crit(-X, X)
    zer = P.real_zeros(-X, X)
    pts = sorted([(x, 'c') for x in crit] + [(x, 'z') for x in zer])
    kinds = []
    for x, t in pts:
        if t == 'z':
            kinds.append('z')
            continue
        q = P.q(x + 0j).real
        k = 'dip' if q > 1 else ('sad' if q < -1 else 'max')
        kinds.append(k)
        tot['dips' if k == 'dip' else ('real_saddles_qlt' if k == 'sad' else 'maxima')] += 1
    for k1, k2 in zip(kinds, kinds[1:]):
        if {k1, k2} == {'dip', 'sad'}:
            tot['connections'] += 1
    tot['samples'] += 1
print(tot, ' connections per unit length:', tot['connections'] / (2 * X * tot['samples']))
