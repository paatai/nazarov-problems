"""Theorem 4.10 of blind_reconstruction_E.md (Gallai-Edmonds argument). Evidence only.

For random S with S cap Delta nonempty, compare, for every l in [1, LMAX]:
  "B_l has a perfect matching"  vs  "every component of B_l has an even number of vertices".
The theorem predicts equality for every l when 1 in pi(S), and for all l >= l_2(J) in general.
Mismatches are printed with J = pi(S) cap Z_{>0}.
Run: nice -n 10 python3 -B check_ge.py [seed]
"""
import os
import random
import sys
import time
import networkx as nx
from groups import make_groups, ZExt
from slabs import slab_graph, perfect_matching, symmetric_closure
from test_x2_x1 import aut_sample

NMAX = int(os.environ.get('NMAX', '24'))
NTRIAL = int(os.environ.get('NTRIAL', '20'))
NAUT = int(os.environ.get('NAUT', '6'))
LMAX = int(os.environ.get('LMAX', '13'))


def run(seed, budget=900):
    rng = random.Random(seed)
    t0 = time.time()
    n = checks = mism = 0
    with_one = 0
    for name, D in make_groups().items():
        if D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for _ in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                gens = [(0, rng.randrange(D.n))]
                for _ in range(rng.choice([1, 1, 2])):
                    gens.append((rng.choice([1, 2, 3, 3, 4, 5]), rng.randrange(D.n)))
                S = symmetric_closure(G, gens)
                if (0, D.e) in S or not G.generates(S):
                    continue
                J = sorted({s[0] for s in S if s[0] > 0})
                n += 1
                with_one += (1 in J)
                for l in range(1, LMAX + 1):
                    H = slab_graph(G, S, 1, l)
                    pm = perfect_matching(H) is not None
                    even = all(len(c) % 2 == 0 for c in nx.connected_components(H))
                    checks += 1
                    if pm != even:
                        mism += 1
                        print('mismatch:', name, 'J', J, 'l', l, 'pm', pm, 'all comps even', even)
    print('ge: instances', n, '(with 1 in J:', with_one, ') checks', checks, 'mismatches', mism,
          'time %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
