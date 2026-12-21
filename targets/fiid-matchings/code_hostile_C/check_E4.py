"""Check of claim E4 of constructor_C.md (hostile audit C): in p3m1, no pair (rotation of order 3, glide) from the windows
R = 1, 2 generates the group; report the index of the translation lattice of <r, g> and its point group order.
Also reports, for comparison, the same statistics for p31m. Uses the independent subgroup code of enum_independent.py.
Run: python3 -B check_E4.py
"""
import sys
sys.dont_write_bytecode = True
from collections import Counter
import enum_independent as E

for name in ('p3m1', 'p31m'):
    for R in (1, 2):
        W = E.window(name, R)
        rots = [g for g in W if E.kind(g) == 'rot3']
        glides = [g for g in W if E.kind(g) == 'glide']
        stats = Counter()
        for r in rots:
            for g in glides:
                K = E.Sub([r, g])
                if K.rank == 2:
                    (a, b), (_, d) = K.L
                    idx = a * d
                else:
                    idx = 'rank%d' % K.rank
                stats[(len(K.P), idx, K.generates_full(name))] += 1
        print(name, 'R=%d' % R, '(|point group|, lattice index, generates) ->', dict(sorted(stats.items(), key=str)))
