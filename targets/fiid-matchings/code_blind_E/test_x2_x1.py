"""Evidence for X2 (range one) and X1(ii) (blind reconstruction E). Run: nice -n 10 python3 -B test_x2_x1.py [x2|x1] [seed]

x2: pi(S) in {-1,0,1}, S cap Delta nonempty; for odd l in {1,3,5,7} compare
    "slab(l) has a perfect matching" with "every component of slab(l) has an even number of vertices".
x1: |Delta| even, <S cap Delta> of odd order, some s with pi(s) even, |pi(s)| <= 3; compute P cap [1,13].
"""
import random
import sys
import time
import networkx as nx
import os
NMAX = int(os.environ.get('NMAX', '12'))
NTRIAL = int(os.environ.get('NTRIAL', '6'))
NAUT = int(os.environ.get('NAUT', '4'))
from groups import make_groups, ZExt
from slabs import slab_graph, perfect_matching, P_set, is_bipartite_cayley, symmetric_closure


def aut_sample(D, rng, k=4):
    auts = D.automorphisms()
    ident = tuple(range(D.n))
    rest = [a for a in auts if a != ident]
    rng.shuffle(rest)
    return [ident] + rest[:k - 1]


def run_x2(seed, budget=900):
    rng = random.Random(seed)
    Gs = make_groups()
    t0 = time.time()
    tested = mism = 0
    for name, D in Gs.items():
        if D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for trial in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                k0 = rng.choice([1, 1, 2])
                k1 = rng.choice([1, 1, 2])
                S0 = [(0, rng.randrange(1, D.n) if D.e == 0 else rng.choice([i for i in range(D.n) if i != D.e]))
                      for _ in range(k0)]
                S1 = [(1, rng.randrange(D.n)) for _ in range(k1)]
                S = symmetric_closure(G, S0 + S1)
                if (0, D.e) in S or not G.generates(S):
                    continue
                tested += 1
                for l in (1, 3, 5, 7):
                    H = slab_graph(G, S, 1, l)
                    pm = perfect_matching(H) is not None
                    comps_even = all(len(c) % 2 == 0 for c in nx.connected_components(H))
                    if pm != comps_even:
                        mism += 1
                        print('MISMATCH', name, 'phi', phi, 'S', S, 'l', l, 'pm', pm, 'compsEven', comps_even)
    print('x2: tested', tested, 'generating sets; mismatches', mism, 'time %.0fs' % (time.time() - t0))


def run_x1(seed, budget=900):
    rng = random.Random(seed)
    Gs = make_groups()
    t0 = time.time()
    tested = bad = 0
    nbip = 0
    for name, D in Gs.items():
        if D.n % 2 == 1 or D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for trial in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                npairs = rng.choice([2, 2, 3])
                gens = []
                for _ in range(npairs):
                    n = rng.choice([0, 1, 1, 2, 2, 3])
                    gens.append((n, rng.randrange(D.n)))
                S = symmetric_closure(G, gens)
                if (0, D.e) in S or not G.generates(S):
                    continue
                if not any(s[0] % 2 == 0 for s in S):
                    continue
                H0 = D.subgroup([s[1] for s in S if s[0] == 0])
                if len(H0) % 2 == 0:
                    continue  # case X1(i)
                tested += 1
                bip = is_bipartite_cayley(G, S)
                nbip += bip
                P = P_set(G, S, 13)
                odd = [l for l in P if l % 2]
                tail = all(l in P for l in range(9, 14))
                if not odd or not tail:
                    bad += 1
                    print('BAD', name, 'phi', phi, 'S', S, 'bip', bip, 'P', P)
    print('x1: tested', tested, '(bipartite %d); without odd element or full tail [9,13]: %d' % (nbip, bad),
          'time %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'x2'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    (run_x2 if mode == 'x2' else run_x1)(seed)
