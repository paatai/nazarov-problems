"""Exploration (evidence only): for random two-ended Cayley graphs Cay(Z x|_phi Delta, S) with |Delta| even, find the
smallest odd l in P (P = levels 1..l slab has a perfect matching).  Reports the distribution, the hardest examples, and any
non-bipartite example without an odd l in P up to LMAX.  Also tests the strengthened statement: if some s in S has even
level, then P contains an odd l.

Usage: python3 explore_odd.py [seed] [n_per_group] [R] [LMAX]
"""
import random
import sys
import time

sys.dont_write_bytecode = True
import slabs_E as sl


def random_S(G, rng, R, kmin=2, kmax=4, allow_level0=True):
    k = rng.randint(kmin, kmax)
    gens = []
    for _ in range(k):
        while True:
            n = rng.randint(0 if allow_level0 else 1, R)
            d = rng.randrange(G.m)
            if n == 0 and (d == G.D.e or G.D.order[d] % 2 == 0):
                continue
            break
        gens.append((n, d))
    return sl.symmetrize(G, gens)


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    per = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    R = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    LMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 25
    rng = random.Random(seed)
    t0 = time.time()
    stats = {"nonbip": 0, "nonbip_odd_found": 0, "bip_nonlp": 0, "bip_nonlp_odd_found": 0, "lp": 0, "lp_odd_found": 0}
    hist = {}
    hardest = []
    bad = []
    for name, gens in sl.GROUPS.items():
        D = sl.FiniteGroup(gens)
        if D.n > 24:
            continue
        auts = D.automorphisms()
        cnt = 0
        tries = 0
        while cnt < per and tries < 50 * per:
            tries += 1
            phi = auts[rng.randrange(len(auts))]
            G = sl.TwoEnded(D, phi)
            S = random_S(G, rng, R)
            if not sl.generates(G, S):
                continue
            cnt += 1
            bip = sl.is_bipartite(G, S)
            lp = sl.level_parity_bipartite(S)
            P = sl.compute_P(G, S, LMAX, rng, odd_only=True, stop_at_odd=True)
            first_odd = P[0] if P else None
            key = "lp" if lp else ("bip_nonlp" if bip else "nonbip")
            stats[key] += 1
            if first_odd is not None:
                stats[key + "_odd_found"] += 1
            if key != "lp":
                hist[first_odd] = hist.get(first_odd, 0) + 1
                hardest.append((first_odd if first_odd else 10 ** 6, name, G.r, S, key))
                if first_odd is None:
                    bad.append((name, phi, S, key))
    hardest.sort(key=lambda x: -x[0])
    print("stats:", stats)
    print("histogram of the smallest odd l in P (non-level-parity examples):", dict(sorted(hist.items(), key=lambda x: (x[0] is None, x[0] or 0))))
    print("hardest examples:")
    for fo, name, r, S, key in hardest[:12]:
        print(f"   first odd = {fo}  Delta={name} ord(phi)={r} {key} S={S}")
    if bad:
        print("NO ODD l IN P UP TO", LMAX, "for:")
        for b in bad[:20]:
            print("  ", b[0], b[3], "S =", b[2], "phi =", b[1])
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
