"""Checks for Proposition 4.5 (level cycles) of blind_reconstruction_E.md. Evidence only.

ham:   for random (Gamma, S) and odd l in [3, 11] such that the distance graph on [1, l] with distances
       J = pi(S) cap Z_{>0} has a Hamiltonian cycle, compare "slab(l) has a perfect matching" with
       "every component of slab(l) has an even number of vertices" (Prop. 4.5 says they agree).
cases: classify X1(ii) instances (|Delta| even, <S cap Delta> odd, some pi(s) even) into
       C (J has an even a and an odd b with gcd 1), B (even values in J, no such pair), A (no even value in J).
Run: nice -n 10 python3 -B check_ham.py [ham|cases] [seed]
"""
import math
import os
import random
import sys
import time
import networkx as nx
from groups import make_groups, ZExt
from slabs import slab_graph, perfect_matching, P_set, symmetric_closure
from test_x2_x1 import aut_sample

NMAX = int(os.environ.get('NMAX', '12'))
NTRIAL = int(os.environ.get('NTRIAL', '6'))
NAUT = int(os.environ.get('NAUT', '4'))


def has_ham_cycle(l, J):
    adj = {v: [w for w in range(1, l + 1) if abs(w - v) in J] for v in range(1, l + 1)}
    path, used = [1], {1}

    def dfs():
        if len(path) == l:
            return abs(path[-1] - 1) in J
        for w in adj[path[-1]]:
            if w not in used:
                used.add(w)
                path.append(w)
                if dfs():
                    return True
                path.pop()
                used.discard(w)
        return False
    return dfs()


def random_S(G, D, rng):
    gens = []
    for _ in range(rng.choice([2, 2, 3])):
        gens.append((rng.choice([0, 1, 1, 2, 2, 3, 4]), rng.randrange(D.n)))
    return symmetric_closure(G, gens)


def run_ham(seed, budget=900):
    rng = random.Random(seed)
    t0 = time.time()
    tested = checks = mism = 0
    for name, D in make_groups().items():
        if D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for _ in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                S = random_S(G, D, rng)
                if (0, D.e) in S or not G.generates(S):
                    continue
                J = {s[0] for s in S if s[0] > 0}
                if not any(j % 2 == 0 for j in J):
                    continue
                tested += 1
                for l in range(3, 12, 2):
                    if not has_ham_cycle(l, J):
                        continue
                    H = slab_graph(G, S, 1, l)
                    pm = perfect_matching(H) is not None
                    ev = all(len(c) % 2 == 0 for c in nx.connected_components(H))
                    checks += 1
                    if pm != ev:
                        mism += 1
                        print('MISMATCH', name, 'phi', phi, 'S', S, 'l', l, pm, ev)
    print('ham: instances', tested, 'checks (instance, odd l with level cycle)', checks, 'mismatches', mism,
          'time %.0fs' % (time.time() - t0))


def run_cases(seed, budget=900):
    rng = random.Random(seed)
    t0 = time.time()
    cnt = {'A': 0, 'B': 0, 'C': 0}
    bad = 0
    for name, D in make_groups().items():
        if D.n % 2 or D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for _ in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                S = random_S(G, D, rng)
                if (0, D.e) in S or not G.generates(S):
                    continue
                if not any(s[0] % 2 == 0 for s in S):
                    continue
                if len(D.subgroup([s[1] for s in S if s[0] == 0])) % 2 == 0:
                    continue
                J = {s[0] for s in S if s[0] > 0}
                ev = [a for a in J if a % 2 == 0]
                od = [b for b in J if b % 2 == 1]
                if any(math.gcd(a, b) == 1 for a in ev for b in od):
                    c = 'C'
                elif ev:
                    c = 'B'
                else:
                    c = 'A'
                cnt[c] += 1
                if c != 'C':
                    P = P_set(G, S, 11)
                    if not any(l % 2 for l in P):
                        bad += 1
                        print('no odd l <= 11 in P:', c, name, S, P)
    print('cases:', cnt, 'A/B instances without odd element of P cap [1,11]:', bad, 'time %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'ham'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    (run_ham if mode == 'ham' else run_cases)(seed)
