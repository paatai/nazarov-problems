"""Case B' of blind_reconstruction_E.md §4.6: S cap Delta empty and no even element of J coprime to an odd one.
Evidence only.

S = {t, u, v}^{+-1} with pi-values from J in {(3, 5, 30), (6, 10, 15)} and random Delta-parts, |Delta| even.
For odd l in [LLO, LHI] report the first l with a perfect matching of B_l, and whether B_l is connected.
Run: nice -n 10 python3 -B check_caseB.py [seed]
"""
import os
import random
import sys
import time
import networkx as nx
from groups import make_groups, ZExt
from slabs import slab_graph, perfect_matching, symmetric_closure, is_bipartite_cayley
from test_x2_x1 import aut_sample

NMAX = int(os.environ.get('NMAX', '8'))
NTRIAL = int(os.environ.get('NTRIAL', '4'))
NAUT = int(os.environ.get('NAUT', '3'))
LLO = int(os.environ.get('LLO', '41'))
LHI = int(os.environ.get('LHI', '121'))


def run(seed, budget=1200):
    rng = random.Random(seed)
    t0 = time.time()
    n = found = 0
    for name, D in make_groups().items():
        if D.n % 2 or D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for J in ((3, 5, 30), (6, 10, 15)):
                for _ in range(NTRIAL):
                    if time.time() - t0 > budget:
                        break
                    S = symmetric_closure(G, [(j, rng.randrange(D.n)) for j in J])
                    if not G.generates(S):
                        continue
                    n += 1
                    first = None
                    for l in range(LLO | 1, LHI + 1, 2):
                        H = slab_graph(G, S, 1, l)
                        if perfect_matching(H) is not None:
                            first = (l, nx.is_connected(H))
                            break
                    found += first is not None
                    print(name, 'J', J, 'bipartite' if is_bipartite_cayley(G, S) else 'non-bipartite',
                          'first odd l in P from', LLO, ':', first, flush=True)
    print('caseB: instances', n, 'with an odd l in P within range:', found, 'time %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
