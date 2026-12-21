"""Hostile test of the conjecture in constructor_B.md, Remark 4.4 (a [to prove] item, not a [proved] claim):
    if Gamma/Delta = Z, |Delta| even and Cay(Gamma,S) is not bipartite, then gcd(P) = 1,
where P = {l : the slab on levels 1..l has a perfect matching}.

Exhaustive (not random) search over small cases: Gamma = Z x|_phi Delta for several (Delta, phi); S = union of 1..3 pairs
{g, g^-1}, g = (n, d), 0 <= n <= NMAX (n = 0 only for d of odd order != 1, so S has no element of even order);
keep S if it generates Gamma and Cay(Gamma,S) is not bipartite (both decided exactly); compute P cap [1, L] with the exact
matching routine until gcd = 1.  Any survivor with gcd != 1 is reported with a certified Tutte barrier for each l not in P.
"""

import itertools
import math
import os
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from za4_slabs_exact import (SemiDirect, certified_pm, cayley_bipartite_exact, kernel_and_level_gcd, max_matching, pid,
                             porder, slab)

CASES = [  # (name, generators of Delta, p with phi = conjugation by p, max level, max number of pairs, max l)
    ("C2, phi=id", [(1, 0)], (0, 1), 5, 4, 16),
    ("C4, phi=id", [(1, 2, 3, 0)], (0, 1, 2, 3), 3, 4, 12),
    ("C4, phi=inv", [(1, 2, 3, 0)], (0, 3, 2, 1), 3, 4, 12),
    ("V4, phi=id", [(1, 0, 3, 2), (2, 3, 0, 1)], (0, 1, 2, 3), 3, 4, 12),
    ("V4, phi order 3", [(1, 0, 3, 2), (2, 3, 0, 1)], (0, 2, 3, 1), 3, 4, 12),
    ("C6, phi=id", [(1, 2, 3, 4, 5, 0)], (0, 1, 2, 3, 4, 5), 2, 4, 10),
    ("C6, phi=inv", [(1, 2, 3, 4, 5, 0)], (0, 5, 4, 3, 2, 1), 2, 4, 10),
    ("S3, phi=id", [(1, 0, 2), (1, 2, 0)], (0, 1, 2), 2, 4, 10),
    ("S3, phi inner", [(1, 0, 2), (1, 2, 0)], (1, 0, 2), 2, 4, 10),
    ("D4, phi inner", [(1, 2, 3, 0), (0, 3, 2, 1)], (1, 2, 3, 0), 2, 3, 10),
    ("A4, phi=id", [(1, 2, 0, 3), (1, 0, 3, 2)], (0, 1, 2, 3), 1, 3, 8),
    ("A4, phi outer", [(1, 2, 0, 3), (1, 0, 3, 2)], (1, 0, 2, 3), 1, 3, 8),
    ("C2^3, phi order 3", [(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)], (2, 3, 4, 5, 0, 1), 1, 4, 10),
]


def has_pm_fast(V, E):
    idx = {v: i for i, v in enumerate(V)}
    adj = [[] for _ in V]
    for u, v in E:
        adj[idx[u]].append(idx[v])
        adj[idx[v]].append(idx[u])
    m = max_matching(len(V), adj)
    return all(x != -1 for x in m)


def main():
    t0 = time.time()
    grand = {"examples": 0, "nonbip": 0, "survivors": 0}
    survivors = []
    for name, gens, p, nmax, kmax, L in CASES:
        G = SemiDirect(gens, p)
        D = sorted(G.D)
        reps, seen = [], set()
        for n in range(0, nmax + 1):
            for d in D:
                if n == 0 and (d == G.e or porder(d) % 2 == 0):
                    continue
                g = (n, d)
                pair = frozenset({g, G.inv(g)})
                if pair not in seen:
                    seen.add(pair)
                    reps.append(pair)
        count = nonbip = 0
        for k in range(1, kmax + 1):
            for combo in itertools.combinations(reps, k):
                S = sorted(set().union(*combo))
                g, K = kernel_and_level_gcd(G, S)
                if g != 1 or len(K) != len(G.D):
                    continue
                count += 1
                if cayley_bipartite_exact(G, S):
                    continue
                nonbip += 1
                P, gg = [], 0
                for l in range(1, L + 1):
                    if has_pm_fast(*slab(G, S, 1, l)):
                        P.append(l)
                        gg = math.gcd(gg, l)
                        if gg == 1:
                            break
                if gg != 1:
                    survivors.append((name, G, S, P, L))
        grand["examples"] += count
        grand["nonbip"] += nonbip
        print(f"{name:16s} generating S: {count:4d}, non-bipartite: {nonbip:4d}, levels <= {nmax}, pairs <= {kmax}, l <= {L}")
    grand["survivors"] = len(survivors)
    print("TOTAL:", grand, f"time {time.time() - t0:.1f}s")
    for name, G, S, P, L in survivors[:10]:
        print("   gcd(P) != 1:", name, "S =", S, "P cap [1,%d] =" % L, P)
        for l in range(1, L + 1):
            if l not in P:
                verdict, U = certified_pm(*slab(G, S, 1, l))
                assert verdict == "no"
        print("      (every l not in P certified by a Tutte barrier)")
    if not survivors:
        print("NO COUNTEREXAMPLE: every non-bipartite generating S found has gcd(P) = 1")
    else:
        print("COUNTEREXAMPLE(S) TO THE CONJECTURE AS STATED (within the l-range searched)")


if __name__ == "__main__":
    main()
