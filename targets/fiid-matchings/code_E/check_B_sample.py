"""Theorem 9 and Corollary 10 of constructor_E.md on constructor B's random sample (evidence only).

The 360 generating sets of code_B/two_ended_slabs.py (seed 4242; 201 non-bipartite, 159 bipartite; |Delta| even; S without
elements of even order) are regenerated with the unmodified copy two_ended_slabs_B_copy.py, replaying its random-number
sequence exactly (random_S and the randomized has_pm are the only consumers), so B's randomized P cap [1,7] is reproduced too.

For every example:
  * Theorem 9 predicts gcd(P) = 1 iff S has no level parity (some s in S has pi(s) even);
  * no level parity: the least odd l in P is found and certified by an explicit perfect matching of the slab (Edmonds' blossom
    algorithm from slabs_E.py; every pair is checked to be an edge and every vertex to be covered once);
  * level parity: for odd l <= 7 every edge of the slab is checked to join levels of different parity, so the slab is
    bipartite with classes of sizes m(l+1)/2 != m(l-1)/2 and l is not in P.
Range-one examples (pi(S) in {-1,0,1}, S cap Delta != {}): Corollary 10 says that an odd l lies in P iff the components of the
slab have even order (|W([1,l],1)| * l with l odd).  For odd l <= 7 this is certified in both directions (an explicit perfect
matching, or a component of odd order).

Usage: python3 check_B_sample.py [LMAX_ODD]
"""

import os
import random
import sys
import time
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import two_ended_slabs_B_copy as B  # noqa: E402
import slabs_E as sl  # noqa: E402


def indexed(V, E):
    idx = {v: i for i, v in enumerate(V)}
    return [(min(idx[u], idx[v]), max(idx[u], idx[v])) for u, v in E]


def certified_pm(V, E):
    pairs = sl.explicit_pm(len(V), indexed(V, E))
    if pairs is None:
        return False
    covered = sorted(i for p in pairs for i in p)
    assert covered == list(range(len(V)))
    return True


def regenerate():
    rng = random.Random(4242)
    rows = []
    for name, (gens, p) in B.GROUPS.items():
        G = B.TwoEnded(gens, p)
        tried = 0
        while tried < 40:
            S = B.random_S(G, rng)
            if not B.generates(G, S):
                continue
            tried += 1
            P = [l for l in range(1, B.LMAX + 1) if B.has_pm(*B.slab(G, S, 1, l), rng)]
            rows.append((name, G, S, P, B.bipartite(G, S)))
    return rows


def main(lmax_odd=41):
    t0 = time.time()
    rows = regenerate()
    n_nonbip = sum(1 for r in rows if not r[4])
    n_bip_gcd1 = sum(1 for r in rows if r[4] and B.gcd_list(r[3]) == 1)
    print(f"regenerated {len(rows)} examples: {n_nonbip} non-bipartite, {len(rows) - n_nonbip} bipartite, "
          f"{n_bip_gcd1} bipartite with gcd(P cap [1,{B.LMAX}]) = 1 (B's randomized P)")
    stats = Counter()
    least_odd = Counter()
    late = []
    r1 = Counter()
    for name, G, S, P, bip in rows:
        m = len(G.D)
        lp = all(s[0] % 2 for s in S)
        if lp:
            stats["LP"] += 1
            assert bip
            for l in range(1, B.LMAX + 1, 2):
                V, E = B.slab(G, S, 1, l)
                assert all((u[0] - v[0]) % 2 for u, v in E)
                assert l not in P
        else:
            stats["bipartite, not LP" if bip else "non-bipartite"] += 1
            found = None
            for l in range(1, lmax_odd + 1, 2):
                if certified_pm(*B.slab(G, S, 1, l)):
                    found = l
                    break
            assert found is not None, (name, S)
            least_odd[found] += 1
            if B.gcd_list(P) != 1:
                late.append((name, S, P, found))
        if all(abs(s[0]) <= 1 for s in S) and any(s[0] == 0 for s in S):
            for l in range(1, B.LMAX + 1, 2):
                V, E = B.slab(G, S, 1, l)
                Ei = indexed(V, E)
                sizes = {len(c) for c in sl.components(len(V), Ei, [False] * len(V))}
                assert len(sizes) == 1 and all(sz % l == 0 for sz in sizes)
                even = all(sz % 2 == 0 for sz in sizes)
                assert certified_pm(V, E) == even
                assert (l in P) == even
                r1["l in P (explicit matching)" if even else "l not in P (odd components)"] += 1
    print("classes:", dict(stats))
    print("least odd l in P (certified), over all examples without level parity:", dict(sorted(least_odd.items())))
    print(f"examples without level parity but gcd(P cap [1,{B.LMAX}]) != 1 in B's window: {len(late)}")
    for name, S, P, found in late:
        print("   ", name, "S =", S, f"P cap [1,{B.LMAX}] =", P, " least odd l in P =", found)
    print("range one, odd l <=", B.LMAX, ":", dict(r1))
    print(f"Theorem 9 criterion confirmed on all {len(rows)} examples; time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main(*map(int, sys.argv[1:]))
