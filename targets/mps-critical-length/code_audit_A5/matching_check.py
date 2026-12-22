# Curated by Paata Ivanisvili
"""Exact test (integer arithmetic, unit 1/Q) of the matching in the proof of Theorem 16: (M1), (M2), (M3) with the constants of the text.
The sets are 1-separated, any K+1 consecutive elements outside Z span at least K+eta.  An adversary chooses the gaps: random, greedy for large D,
greedy for small D, as dense as possible, or close to the lattice.  Evidence only; the proof does not use it."""
import random
import sys


def build(K, eta, Q, nblocks, L, mode, rng):
    """returns the list of elements (in units 1/Q) and marks; the adversary for D simulates the algorithm of the text."""
    lam = [0]; D = 0
    for _ in range(nblocks):
        for _ in range(rng.choice([1, 1, 2, 5, 30])): lam.append(lam[-1] + Q * rng.choice([1, 1, 1, 2]))      # a run in Z
        n = rng.choice([1, 2, K, K + 1, L // 3, L]); start = lam[-1] + Q + (rng.randrange(1, Q) if mode in ('random', 'dense') else rng.choice([1, 2, Q // 2, Q - 1]))
        blk = [start]; b = 1 if D <= 0 else 0; D += (start // Q + b) * Q - start
        while len(blk) < n:
            lo = blk[-1] + Q
            if len(blk) >= K: lo = max(lo, blk[-K] + K * Q + eta)
            cand = [x for x in ({lo, lo + 1, lo + eta, (lo // Q + 1) * Q + 1, (lo // Q + 1) * Q - 1, lo + rng.randrange(0, 2 * Q)} if mode != 'dense' else {lo, lo + 1}) if x >= lo and x % Q]
            res = []
            for x in cand:
                bb, d = b, D
                if bb == 1 and d >= Q and x // Q >= blk[-1] // Q + 2: bb = 0
                elif bb == 0 and d <= -Q: bb = 1
                res.append((d + (x // Q + bb) * Q - x, x, bb))
            pick = rng.choice(res) if mode in ('random', 'dense', 'near') else (max(res) if mode == 'up' else min(res))
            D, x, b = pick; blk.append(x)
        lam += blk; lam.append((lam[-1] // Q + 2) * Q)
    return lam


def check(lam, K, eta, Q):
    inZ = [x % Q == 0 for x in lam]; R = {x for x, z in zip(lam, inZ) if z}
    assert all(b - a >= Q for a, b in zip(lam, lam[1:]))
    G = K * (-(-Q // eta)); rho = (K + 1) * (K + 4) * Q * Q / eta                               # in units 1/Q
    D = 0; Dmin = Dmax = 0; far = 0; i = 0; prev = None; N = len(lam); mS = {}; blocks = []
    while i < N:
        if inZ[i]: i += 1; continue
        e = i
        while e < N and not inZ[e]: e += 1
        B = lam[i:e]
        for a in range(len(B) - K): assert B[a + K] - B[a] >= K * Q + eta, 'hypothesis'
        b = 1 if D <= 0 else 0
        for j, x in enumerate(B):
            if j:
                if b == 1 and D >= Q and x // Q >= B[j - 1] // Q + 2: b = 0
                elif b == 0 and D <= -Q: b = 1
            m = (x // Q + b) * Q; assert abs(m - x) < Q and m not in R and (prev is None or m > prev); prev = m; mS[x] = m
            D += m - x; Dmin = min(Dmin, D); Dmax = max(Dmax, D)
        blocks.append(B); i = e
    used = set(mS.values())
    for B in blocks:
        H = [n * Q for n in range(B[0] // Q, B[-1] // Q + 2)]; assert not R & set(H) and len(H) >= len(B) + 1
        free = [h for h in H if h not in used]; assert free
        k = 0
        for x in B:
            while k + 1 < len(free) and abs(free[k + 1] - x) <= abs(free[k] - x): k += 1
            far = max(far, abs(free[k] - x))
    assert -2 * Q < Dmin and Dmax < (G + 2) * Q and far <= rho, (Dmin / Q, Dmax / Q, far / Q)
    return Dmin / Q, Dmax / Q, G + 2, far / Q, rho / Q


if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1); Q = 1000; tot = 0; best = {}
    for K in (1, 2, 3, 5, 8):
        for eta in (1000, 500, 210, 50, 7):
            G = K * (-(-Q // eta)); L = min(6 * G + 20, 4000)
            for mode in ('random', 'dense', 'near', 'up', 'down'):
                for _ in range(12 if L < 1000 else 3):
                    r = check(build(K, eta, Q, 8, L, mode, rng), K, eta, Q); tot += 1
                    k = (K, eta / Q); o = best.get(k, (0, 0, r[2], 0, r[4])); best[k] = (min(o[0], r[0]), max(o[1], r[1]), r[2], max(o[3], r[3]), r[4])
    print('%d sets, no violation' % tot)
    print(' K   eta   min D   max D  (bound K*ceil(1/eta)+2)   max distance to a spare  (bound rho)')
    for (K, eta), v in best.items(): print('%2d  %.3f  %6.2f  %7.2f  %6d  %10.2f  %12.1f' % (K, eta, *v))
