"""Coverage of the single-t line construction (Corollary 4.3 of blind_reconstruction_E.md). Evidence only.

K(t,s) = < t^a (s t^{-2m}) t^{-a} : a odd >  for t in S with pi(t) = 1 and s in S with pi(s) = 2m even.
Cor 4.3: if |K(t,s)| is even then every odd l >= 2m + 2*ord(phi_t) - 1 lies in P.
Run: nice -n 10 python3 -B check_e1.py [example|coverage] [seed]
"""
import os
import random
import sys
import time
from groups import make_groups, ZExt
from slabs import P_set, is_bipartite_cayley, symmetric_closure
from test_x2_x1 import aut_sample

NMAX = int(os.environ.get('NMAX', '12'))
NTRIAL = int(os.environ.get('NTRIAL', '6'))
NAUT = int(os.environ.get('NAUT', '4'))


def K_ts(G, t, s):
    D = G.D
    m2 = s[0]
    es = G.mul(s, G.word_pow(t, -m2))
    assert es[0] == 0
    gens = set()
    ta = t
    t2 = G.mul(t, t)
    for _ in range(2 * G.r + 2):  # odd a = 1, 3, 5, ... covers every odd power of phi_t
        c = G.mul(G.mul(ta, es), G.inv(ta))
        gens.add(c[1])
        ta = G.mul(ta, t2)
    return D.subgroup(sorted(gens))


def e1_applies(G, S):
    ts = [s for s in S if s[0] == 1]
    ev = [s for s in S if s[0] % 2 == 0 and s[0] >= 0]
    for t in ts:
        for s in ev:
            if len(K_ts(G, t, s)) % 2 == 0:
                return True
    return False


def example():
    D = make_groups()['A4']
    # phi = conjugation by the transposition (0 3) on A4 (an outer automorphism)
    tr = (3, 1, 2, 0)
    idx = {g: k for k, g in enumerate(D.els)}

    def conj(p):
        q = tuple(tr[p[tr[x]]] for x in range(4))
        return q
    phi = tuple(idx[conj(D.els[i])] for i in range(D.n))
    G = ZExt(D, phi)
    c123 = idx[(0, 2, 3, 1)]  # the 3-cycle 1->2->3->1
    S = symmetric_closure(G, [(1, D.e), (0, c123)])
    print('example Z x|_phi A4, phi = conj by (0 3); S =', S, 'generates:', G.generates(S))
    print('  bipartite:', is_bipartite_cayley(G, S))
    print('  |K(t,s)| =', len(K_ts(G, (1, D.e), (0, c123))), '; E1 applies:', e1_applies(G, S))
    print('  P cap [1,9] =', P_set(G, S, 9))


def coverage(seed, budget=900):
    rng = random.Random(seed)
    Gs = make_groups()
    t0 = time.time()
    tested = cov = 0
    uncovered = []
    for name, D in Gs.items():
        if D.n % 2 == 1 or D.n > NMAX:
            continue
        for phi in aut_sample(D, rng, NAUT):
            G = ZExt(D, phi)
            for trial in range(NTRIAL):
                if time.time() - t0 > budget:
                    break
                gens = [(1, rng.randrange(D.n))]
                for _ in range(rng.choice([1, 1, 2])):
                    gens.append((rng.choice([0, 0, 1, 2]), rng.randrange(D.n)))
                S = symmetric_closure(G, gens)
                if (0, D.e) in S or not G.generates(S):
                    continue
                if not any(s[0] % 2 == 0 for s in S):
                    continue
                if len(D.subgroup([s[1] for s in S if s[0] == 0])) % 2 == 0:
                    continue
                tested += 1
                if e1_applies(G, S):
                    cov += 1
                else:
                    P = P_set(G, S, 11)
                    uncovered.append((name, S, P))
    print('coverage: tested', tested, 'covered by Cor 4.3 (single t):', cov, 'time %.0fs' % (time.time() - t0))
    for name, S, P in uncovered[:15]:
        print('  not covered:', name, 'S', S, 'P cap [1,11]', P)
    print('  uncovered without odd element of P cap [1,11]:',
          sum(1 for _, _, P in uncovered if not any(l % 2 for l in P)))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'example'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    example() if mode == 'example' else coverage(seed)
