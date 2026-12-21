"""Level 2: numerical audit of L3, L5, L6 (C1) and the Step-1 quantities on slabs with no perfect matching.
Evidence only.

For random generating sets (and case-B' sets with pi-values (3,5,30), (6,10,15)) and every l <= LMAX with l not in P:
compute the Gallai-Edmonds sets of Sigma_l (v in D iff nu(Sigma_l - v) = nu(Sigma_l)), and check
  L3(a) D, A, C are unions of levels (two random vertices per level agree),
  L3(b) no level of I_D is Lambda-adjacent to a level of I_C,
  L3(c) h_J and |J| odd for every D-cluster J,
  L3(d) def = m (sum_J 1/h_J - |I_A|),
  L6 (C1) the identity and the bound <= 2 sigma_Q,
  L5   I_C contains no R consecutive levels.
Run: nice -n 10 python3 -B check_ge_l2.py [seed]
"""
import os
import random
import sys
import time
from fractions import Fraction
import networkx as nx
from groups import make_groups, ZExt
from slabs import slab_graph, symmetric_closure
from test_x2_x1 import aut_sample

NMAX = int(os.environ.get('NMAX', '12'))
NTRIAL = int(os.environ.get('NTRIAL', '6'))
NAUT = int(os.environ.get('NAUT', '3'))
LMAX = int(os.environ.get('LMAX', '13'))
LMAXB = int(os.environ.get('LMAXB', '39'))


def nu(H):
    return len(nx.max_weight_matching(H, maxcardinality=True))


def ge_levels(G, S, l, rng):
    H = slab_graph(G, S, 1, l)
    n0 = nu(H)
    lev = {}
    for v in H.nodes:
        lev.setdefault(v[0], []).append(v)
    inD = {}
    for n, vs in lev.items():
        picks = rng.sample(vs, min(2, len(vs)))
        res = []
        for v in picks:
            H2 = H.copy()
            H2.remove_node(v)
            res.append(nu(H2) == n0)
        if len(set(res)) != 1:
            return None, 'L3(a) fails for D at level %d' % n
        inD[n] = res[0]
    D = {v for v in H.nodes if inD[v[0]]}
    A = {w for v in D for w in H.neighbors(v)} - D
    IA = {v[0] for v in A}
    for n in IA:
        if not all(v in A for v in lev[n]):
            return None, 'L3(a) fails for A at level %d' % n
    ID = {n for n in inD if inD[n]}
    IC = set(lev) - ID - IA
    return (H, n0, ID, IA, IC), None


def check(G, S, l, rng, Q):
    m, R = G.D.n, max(Q)
    out, err = ge_levels(G, S, l, rng)
    if err:
        return True, [err]
    H, n0, ID, IA, IC = out
    dfc = H.number_of_nodes() - 2 * n0
    if dfc == 0:
        return False, []
    errs = []
    for n in ID:
        for q in Q:
            for n2 in (n + q, n - q):
                if n2 in IC:
                    errs.append('L3(b)')
    L = nx.Graph()
    L.add_nodes_from(ID)
    L.add_edges_from((n, n + q) for n in ID for q in Q if n + q in ID)
    clusters = [sorted(c) for c in nx.connected_components(L)]
    tot = Fraction(0)
    hs = []
    for J in clusters:
        HJ = H.subgraph([v for v in H.nodes if v[0] in set(J)])
        ncomp = nx.number_connected_components(HJ)
        h = m // ncomp
        hs.append(h)
        if h % 2 == 0 or len(J) % 2 == 0:
            errs.append('L3(c) h_J=%d |J|=%d' % (h, len(J)))
        tot += Fraction(1, h)
    if dfc != m * (tot - len(IA)):
        errs.append('L3(d)')
    lam = {n: sum((n + q > l) + (n - q < 1) for q in Q) for n in range(1, l + 1)}
    eps = []
    for J in clusters:
        sJ = set(J)
        eps.append(sum(sum(1 for n in J if n + q not in sJ) - 1 for q in Q))
    beta = {a: 2 * len(Q) - sum(1 for n in ID if abs(n - a) in Q) for a in IA}
    lhs = 2 * len(Q) * (len(clusters) - len(IA)) + 2 * sum(eps) + sum(beta.values())
    rhs = sum(lam[n] for n in ID)
    if lhs != rhs or rhs > 2 * sum(Q) or min(eps, default=0) < 0 or min(beta.values(), default=0) < 0:
        errs.append('C1 lhs=%d rhs=%d' % (lhs, rhs))
    run = best = 0
    for n in range(1, l + 1):
        run = run + 1 if n in IC else 0
        best = max(best, run)
    if best >= R:
        errs.append('L5: %d consecutive C-levels, R=%d' % (best, R))
    return True, errs


def run(seed, budget=1500):
    rng = random.Random(seed)
    t0 = time.time()
    stats = {'slabs_no_pm': 0, 'errors': 0, 'instances': 0, 'B_instances': 0}
    for name, D in make_groups().items():
        if D.n % 2 or D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            jobs = []
            for _ in range(NTRIAL):
                gens = [(rng.choice([0, 1, 2, 3, 4]), rng.randrange(D.n)) for _ in range(rng.choice([2, 3]))]
                jobs.append((gens, LMAX))
            if D.n <= int(os.environ.get('NBMAX', '4')):
                for _ in range(int(os.environ.get('NBTRIAL', '1'))):
                    for J in ((3, 5, 30), (6, 10, 15)):
                        jobs.append(([(j, rng.randrange(D.n)) for j in J], LMAXB))
            for gens, lmax in jobs:
                if time.time() - t0 > budget:
                    break
                S = symmetric_closure(G, gens)
                if (0, D.e) in S or not G.generates(S):
                    continue
                Q = sorted({s[0] for s in S if s[0] > 0})
                stats['instances'] += 1
                stats['B_instances'] += lmax == LMAXB
                for l in range(1, lmax + 1):
                    no_pm, errs = check(G, S, l, rng, Q)
                    stats['slabs_no_pm'] += no_pm
                    if errs:
                        stats['errors'] += 1
                        print('ERROR', name, 'S', S, 'l', l, errs, flush=True)
    print('ge_l2:', stats, 'time %.0fs' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
