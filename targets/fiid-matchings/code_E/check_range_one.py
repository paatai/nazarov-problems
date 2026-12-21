"""Exact check of Corollary 10 of constructor_E.md (range one): if pi(S) is contained in {-1,0,1} and S meets Delta, then
    P = {l >= 1 : l is even, or |W([1,l],1)| is even},
where W([1,l],1) is the set of d in Delta with (1,d) in the component of (1,e) in the slab on the levels 1..l.

Both directions are certified exactly for every l <= LMAX:
  * l predicted in P: an explicit perfect matching (Edmonds' blossom algorithm, every pair checked to be an edge);
  * l predicted not in P: every component of the slab has odd order (so no perfect matching exists).

Usage: python3 check_range_one.py [seed] [n_per_group] [LMAX]
"""
import random
import sys
import time

sys.dont_write_bytecode = True
import slabs_E as sl


def random_S_range_one(G, rng, odd0):
    """Level-0 generators are drawn from odd0 (non-identity elements of odd order), so that |<S cap Delta>| is odd and
    the case of Corollary 10 not already settled by Theorem 9(i) is the one tested."""
    gens = []
    for _ in range(rng.randint(1, 2)):
        gens.append((0, odd0[rng.randrange(len(odd0))]))
    for _ in range(rng.randint(1, 2)):
        gens.append((1, rng.randrange(G.m)))
    return sl.symmetrize(G, gens)


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    per = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    LMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    rng = random.Random(seed)
    t0 = time.time()
    n_examples = n_pairs = n_in = n_out = 0
    h_even_examples = 0
    first_full = {}
    for name, gens in sl.GROUPS.items():
        D = sl.FiniteGroup(gens)
        if D.n > 24:
            continue
        odd0 = [d for d in range(D.n) if d != D.e and D.order[d] % 2 == 1]
        if not odd0:
            continue
        auts = D.automorphisms()
        cnt = tries = 0
        while cnt < per and tries < 50 * per:
            tries += 1
            phi = auts[rng.randrange(len(auts))]
            G = sl.TwoEnded(D, phi)
            S = random_S_range_one(G, rng, odd0)
            if not sl.generates(G, S):
                continue
            cnt += 1
            n_examples += 1
            H = D.subgroup([d for (n, d) in S if n == 0])
            if len(H) % 2 == 0:
                h_even_examples += 1
            full = None
            for l in range(1, LMAX + 1):
                W, _ = sl.loop_group(G, S, range(1, l + 1), 1)
                if full is None and len(W) == G.m:
                    full = l
                predicted = (l % 2 == 0) or (len(W) % 2 == 0)
                V, E = sl.slab_graph(G, S, range(1, l + 1))
                n = len(V)
                if predicted:
                    pm = sl.explicit_pm(n, E)
                    assert pm is not None, ("formula predicts a perfect matching, none found", name, S, l)
                    n_in += 1
                else:
                    comps = sl.components(n, E, [False] * n)
                    assert all(len(c) % 2 == 1 for c in comps), ("formula predicts odd components", name, S, l)
                    assert all(len(c) == len(W) * l for c in comps)
                    n_out += 1
                n_pairs += 1
            first_full[full] = first_full.get(full, 0) + 1
    print(f"range one: {n_examples} generating sets ({h_even_examples} with |<S cap Delta>| even), {n_pairs} slabs l <= {LMAX}:")
    print(f"  formula verified exactly: {n_in} slabs with an explicit perfect matching, {n_out} slabs with all components odd")
    print("  histogram of the least l with W([1,l],1) = Delta (None: not reached by LMAX):",
          dict(sorted(first_full.items(), key=lambda x: (x[0] is None, x[0] or 0))))
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
