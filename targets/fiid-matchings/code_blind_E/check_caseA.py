"""Case A of blind_reconstruction_E.md §4.6 (every even-pi generator lies in Delta). Evidence only.

For random case-A instances and odd l in {3,5,7}: is B_l connected, and does the quotient Q_E of B_l by a Sylow
2-subgroup E (left multiplication) have a Hamiltonian cycle (bounded DFS)?  If both hold for some odd l, Prop. 4.4
proves l in P.  Also records P cap [1,9].
Run: nice -n 10 python3 -B check_caseA.py [seed]
"""
import os
import random
import sys
import time
import networkx as nx
from groups import make_groups, ZExt
from slabs import slab_graph, perfect_matching, P_set, symmetric_closure
from test_x2_x1 import aut_sample

NMAX = int(os.environ.get('NMAX', '24'))
NTRIAL = int(os.environ.get('NTRIAL', '30'))
NAUT = int(os.environ.get('NAUT', '6'))


def sylow2(D):
    v = 1
    while D.n % (2 ** v) == 0:
        v += 1
    target = 2 ** (v - 1)
    two = [i for i in range(D.n) if (D.order(i) & (D.order(i) - 1)) == 0]
    gens, cur = [], {D.e}
    while len(cur) < target:
        for a in two:
            if a in cur:
                continue
            new = D.subgroup(gens + [a])
            if (len(new) & (len(new) - 1)) == 0:
                gens, cur = gens + [a], new
                break
        else:
            raise RuntimeError('no Sylow 2-subgroup found')
    return cur


def quotient(G, S, E, l):
    D = G.D
    H = slab_graph(G, S, 1, l)

    def orb(v):
        n, i = v
        return (n, min(D.mul[G.phipow(-n, e)][i] for e in E))
    Q = nx.Graph()
    Q.add_nodes_from({orb(v) for v in H.nodes})
    for a, b in H.edges:
        oa, ob = orb(a), orb(b)
        if oa != ob:
            Q.add_edge(oa, ob)
    return H, Q


def ham_cycle(Q, tlimit=2.0):
    nodes = list(Q.nodes)
    N = len(nodes)
    if N < 3:
        return False
    start = min(nodes, key=lambda v: Q.degree(v))
    path, used = [start], {start}
    t0 = time.time()

    def dfs():
        if time.time() - t0 > tlimit:
            raise TimeoutError
        if len(path) == N:
            return Q.has_edge(path[-1], start)
        nb = sorted((w for w in Q.neighbors(path[-1]) if w not in used), key=lambda w: Q.degree(w))
        for w in nb:
            used.add(w)
            path.append(w)
            if dfs():
                return True
            path.pop()
            used.discard(w)
        return False
    try:
        return dfs()
    except TimeoutError:
        return None


def run(seed, budget=600):
    rng = random.Random(seed)
    t0 = time.time()
    n = cov = undecided = bad = 0
    for name, D in make_groups().items():
        if D.n % 2 or D.n > NMAX:
            continue
        E = sylow2(D)
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for _ in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                gens = [(0, rng.randrange(D.n))]
                for _ in range(rng.choice([1, 1, 2])):
                    gens.append((rng.choice([1, 1, 3]), rng.randrange(D.n)))
                S = symmetric_closure(G, gens)
                if (0, D.e) in S or not G.generates(S):
                    continue
                if len(D.subgroup([s[1] for s in S if s[0] == 0])) % 2 == 0:
                    continue
                n += 1
                covered, timeout = False, False
                for l in (3, 5, 7):
                    H, Q = quotient(G, S, E, l)
                    if not nx.is_connected(H):
                        continue
                    h = ham_cycle(Q)
                    if h is None:
                        timeout = True
                    elif h:
                        covered = True
                        assert perfect_matching(H) is not None
                        break
                cov += covered
                undecided += (not covered) and timeout
                if not covered:
                    P = P_set(G, S, 9)
                    if not any(x % 2 for x in P):
                        bad += 1
                    print('not covered:', name, 'S', S, 'timeout' if timeout else '', 'P cap [1,9]', P)
    print('caseA: instances', n, 'covered by Prop 4.4 with E = Sylow-2 and l in {3,5,7}:', cov,
          'undecided (DFS timeout):', undecided, 'uncovered without odd element of P cap [1,9]:', bad,
          'time %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
