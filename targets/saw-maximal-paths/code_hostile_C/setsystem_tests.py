"""Hostile audit C. Brute-force tests of Lemma 2.1 (block hypercube lemma) and Lemma 2.2 (averaged block lemma).
(1) Every nonempty S in 2^E, |E| = 4 (65 535 families): kmin(S) := min over x in S of the maximal number of y in S whose
    differences x^y are nonempty and pairwise disjoint.  Check |S| >= 2^kmin.  Also report the families attaining
    equality and the largest kmin for each |S|.
(2) Random families for |E| = 5, 6, 7 (same check).
(3) Lemma 2.2 for random families and random partitions: log2|S| >= mean F(x).
Also: the linear-independence variant (differences linearly independent over GF(2) instead of disjoint) is false
(S = {0, a, b}); the disjointness hypothesis is needed."""
import itertools, math, random

def maxpack(sets):
    """maximum number of pairwise disjoint sets (bitmasks) in the list (branch and bound, small inputs)."""
    sets = sorted(set(sets), key=lambda s: bin(s).count("1"))
    best = 0
    def rec(i, used, k):
        nonlocal best
        if k + (len(sets) - i) <= best:
            return
        if i == len(sets):
            best = max(best, k); return
        s = sets[i]
        if not (s & used):
            rec(i + 1, used | s, k + 1)
        rec(i + 1, used, k)
    rec(0, 0, 0)
    return best

def kmin(S):
    return min(maxpack([x ^ y for y in S if y != x]) for x in S)

def lemma22(S, blocks):
    F = 0
    for x in S:
        F += sum(1 for B in blocks if any(y != x and (x ^ y) & ~B == 0 for y in S))
    return math.log2(len(S)) + 1e-12 >= F / len(S)

if __name__ == "__main__":
    E = 4; U = list(range(1 << E)); bad = 0; tight = 0; bysize = {}
    for mask in range(1, 1 << (1 << E)):
        S = [u for u in U if mask >> u & 1]
        k = kmin(S)
        if len(S) < 2 ** k: bad += 1
        if len(S) == 2 ** k and k >= 1: tight += 1
        bysize[len(S)] = max(bysize.get(len(S), 0), k)
    print(f"|E|=4: all {2**16-1} families: violations of |S|>=2^kmin: {bad}; families with |S| = 2^kmin, k>=1: {tight}")
    print("   max kmin by |S|:", dict(sorted(bysize.items())))
    rng = random.Random(7); bad = 0; tot = 0
    for E in (5, 6, 7):
        for _ in range(4000):
            m = rng.randint(2, 24)
            S = rng.sample(range(1 << E), m)
            # bias towards structured families: unions of random subcubes
            if rng.random() < 0.5:
                base = rng.randrange(1 << E); dirs = [rng.randrange(1, 1 << E) for _ in range(rng.randint(1, 4))]
                S = list({base ^ sum(d for d, b in zip(dirs, bits) if b) for bits in itertools.product((0, 1), repeat=len(dirs))} | set(S[:rng.randint(0, 4)]))
            tot += 1
            if len(S) < 2 ** kmin(S): bad += 1
    print(f"random families |E| in {{5,6,7}}: {tot} tested, violations: {bad}")
    bad = 0; tot = 0
    for _ in range(4000):
        E = rng.randint(3, 8); S = rng.sample(range(1 << E), rng.randint(1, min(40, 1 << E)))
        labels = [rng.randrange(rng.randint(1, E)) for _ in range(E)]
        blocks = [sum(1 << e for e in range(E) if labels[e] == b) for b in set(labels)]
        tot += 1
        if not lemma22(S, blocks): bad += 1
    print(f"Lemma 2.2: {tot} random (S, partition) pairs, violations: {bad}")
    a, b = 0b0011, 0b0101  # independent over GF(2), not disjoint
    S = [0, a, b]
    print("linear-independence variant, S = {0,a,b}: |S| = 3 < 4 although every element has 2 independent differences")
