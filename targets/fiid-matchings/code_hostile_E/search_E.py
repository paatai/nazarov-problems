"""Hostile audit E: certified P for random and targeted two-ended examples; tests Theorem 9 (i)-(iii),
Corollary 10 and, on every slab without a perfect matching, Lemmas 2-7 and (C1)-(C3) (see hostile_E.py).
Usage: python3 search_E.py SEED PER_GROUP MODE   (MODE in random, targeted, rangeone)
"""
import sys, random, time, math
from collections import Counter
sys.path.insert(0, '.')
from hostile_E import *

SEED = int(sys.argv[1]); PER = int(sys.argv[2]); MODE = sys.argv[3]
rng = random.Random(SEED)
G = make_groups()
EVEN = ['C2', 'C4', 'V4', 'C6', 'S3', 'C8', 'C2xC4', 'D4', 'Q8', 'C2^3', 'C12', 'C2xC6', 'A4', 'D6', 'Dic3',
        'S4', 'SL23', 'C2xA4', 'D12']
ODD = ['C3', 'C5']
AUTS = {k: G[k].automorphisms() for k in EVEN + ODD + ['D5']}
LMAX = {2: 41, 4: 41, 6: 41, 8: 37, 10: 33, 12: 33, 24: 25, 3: 21, 5: 21}

def rand_elem(D, odd_only=False, nonid=False):
    if odd_only and nonid and not any(D.order[x] % 2 == 1 and x != D.e for x in range(D.m)):
        odd_only = False
    while True:
        x = rng.randrange(D.m)
        if nonid and x == D.e: continue
        if odd_only and D.order[x] % 2 == 0: continue
        return x

def make_S(D, phi, levels, odd0=True):
    Gm = Gamma(D, phi)
    S = []
    for k in levels:
        if k == 0:
            S.append((rand_elem(D, odd_only=odd0, nonid=True), 0))
        else:
            S.append((rand_elem(D), k))
    return Gm, Gm.symmetrize(S)

def gen_random(name):
    D = G[name]
    for _ in range(200):
        phi = rng.choice(AUTS[name])
        ng = rng.choice([2, 2, 3, 3, 4])
        R = rng.choice([2, 3, 4, 5])
        levels = [rng.randint(0, R) for _ in range(ng)]
        if all(k == 0 for k in levels): continue
        Gm, S = make_S(D, phi, levels, odd0=rng.random() < 0.8)
        if len({abs(s[1]) for s in S if s[1]}) > 4: continue
        if Gm.generates(S):
            return Gm, S
    return None

TARGET_Q = [[1, 2], [2, 3], [1, 4], [3, 4], [2, 5], [4, 5], [1, 2, 3], [3, 4, 5], [2, 3, 5], [1, 2, 5]]
TARGET_ODD = [[1], [3], [1, 3], [3, 5], [5], [1, 5], [1, 3, 5]]

def gen_targeted(name, kind):
    D = G[name]
    for _ in range(400):
        phi = rng.choice(AUTS[name])
        if kind == 'S0empty':
            Q = rng.choice(TARGET_Q); levels = list(Q) + ([rng.choice(Q)] if rng.random() < 0.3 else [])
            Gm, S = make_S(D, phi, levels)
        else:  # S0 nonempty with |H| odd >= 3 and every nonzero level odd
            if not any(D.order[x] % 2 == 1 and x != D.e for x in range(D.m)): return None
            Q = rng.choice(TARGET_ODD); levels = [0] + list(Q) + ([0] if rng.random() < 0.3 else [])
            Gm, S = make_S(D, phi, levels, odd0=True)
            H = D.subgroup([s[0] for s in S if s[1] == 0])
            if len(H) % 2 == 0: continue
        if Gm.generates(S):
            return Gm, S
    return None

def gen_rangeone(name):
    D = G[name]
    for _ in range(400):
        phi = rng.choice(AUTS[name])
        n0 = rng.choice([1, 1, 2]); n1 = rng.choice([1, 1, 2])
        levels = [0] * n0 + [1] * n1
        Gm, S = make_S(D, phi, levels, odd0=rng.random() < 0.85)
        if Gm.generates(S):
            return Gm, S
    return None

def describe(Gm, S):
    return "phi_order=%d S=%s" % (Gm.ophi, [(s[1], s[0]) for s in S if s[1] >= 0])

stats = Counter(); least_odd = Counter(); conductors = []; t0 = time.time()
nonpm_checked = 0; tight = 0; flagged = []
names = EVEN + (ODD if MODE == 'random' else [])
for name in names:
    D = G[name]
    for it in range(PER):
        if MODE == 'random':
            ex_ = gen_random(name)
        elif MODE == 'targeted':
            ex_ = gen_targeted(name, 'S0empty' if it % 2 == 0 else 'S0odd')
        else:
            ex_ = gen_rangeone(name)
        if ex_ is None: continue
        Gm, S = ex_
        ex = Example(Gm, S)
        L = LMAX[D.m]
        res = ex.analyse(list(range(1, L + 1)))
        P = {l: res[l]['pm'] for l in res}
        for l in res:
            if not res[l]['pm']:
                nonpm_checked += 1; tight += res[l]['C3_tight']
        odd_in_P = [l for l in P if P[l] and l % 2 == 1]
        m = D.m; Heven = len(ex.H) % 2 == 0
        cls = ('m_odd' if m % 2 else ('Heven' if Heven else ('LP' if ex.LP else ('nonLP_bip' if ex.bip else 'nonLP_nonbip'))))
        stats[cls] += 1
        # Theorem 9 (iii)
        if m % 2 == 1 or ex.LP:
            assert not odd_in_P, ("Theorem 9(iii) violated", name, describe(Gm, S))
        # Theorem 9 (i)
        if Heven:
            assert all(P.values()), ("Theorem 9(i) violated", name, describe(Gm, S))
        # Theorem 9 (ii): expect an odd element (theorem only promises ell >= ell*)
        if m % 2 == 0 and not ex.LP:
            if odd_in_P:
                least_odd[(cls, min(odd_in_P))] += 1
            else:
                flagged.append((name, describe(Gm, S), [l for l in P if P[l]]))
            c = conductor_certified(P, L)
            if c is not None: conductors.append((c, name))
        # Corollary 10
        if MODE == 'rangeone':
            assert ex.Q == [1] and ex.S0
            for l in P:
                w = len(Gm.loop_group(range(1, l + 1), 1, S))
                assert P[l] == (l % 2 == 0 or w % 2 == 0), ("Corollary 10 violated", name, describe(Gm, S), l)
            stats['cor10_slabs'] += len(P)
            stats['cor10_odd_not_in_P'] += sum(1 for l in P if not P[l])
print("mode", MODE, "seed", SEED, "per", PER, "time %.1fs" % (time.time() - t0))
print("classes", dict(stats))
print("least odd ell in P (non-LP, |Delta| even, |H| odd or even):", dict(sorted(least_odd.items())))
print("non-PM slabs fully checked (GE certified, Lemmas 2-7, (C1)-(C3) exact):", nonpm_checked, "; (C3) tight:", tight)
if conductors:
    cs = Counter(c for c, _ in conductors)
    print("certified conductors c (P contains [c, oo)) for non-LP |Delta| even:", dict(sorted(cs.items())))
print("flagged (non-LP, |Delta| even, no odd ell in P up to LMAX):", len(flagged))
for f in flagged: print("  FLAG", f)
