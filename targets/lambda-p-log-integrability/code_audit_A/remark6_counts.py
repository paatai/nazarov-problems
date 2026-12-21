# Curated by Paata Ivanisvili
# Hostile audit A, target lambda-p-log-integrability.  Exact brute-force checks of the combinatorics of Remark 6.
#
#  (1) E({0,1}^r) = 6^r, |Q| = 6^r - 2*4^r + 2^r (Q = solutions of a+b=c+d with four distinct points), every point lies in the same
#      number of elements of Q, the numbers of ordered pairs (q,q') with |q cap q'| = 1, 2, >= 3, against the bounds
#      16*18^r, 144*12^r, 96*6^r of the report.
#  (2) exact variance of X against the sum of the three bounds.
#  (3) number of pairs (a; d_1..d_k), d_i != 0, with H(a;d_1..d_k) inside {0,1}^r, against (2k+2)^r.
#  (4) at most two points of {0,1}^r on a line, checked directly.
#  (5) transfer to Z: phi(m) = sum m_j N_j with N_j = W^{j-1}: an arithmetic progression of integers with at most D terms meets
#      phi({0,1}^r) in at most two points when W > 4D+1, while a long progression contains the whole set.
import itertools
import math
import random

random.seed(5)


def solutions(r):
    pts = list(range(2 ** r))
    dig = [[(x >> i) & 1 for i in range(r)] for x in pts]
    # code of a sum in base 3
    code = [sum(3 ** i * dig[x][i] for i in range(r)) for x in pts]
    by = {}
    for a in pts:
        for b in pts:
            by.setdefault(code[a] + code[b], []).append((a, b))
    allsol = sum(len(v) ** 2 for v in by.values())
    Q = [(a, b, c, d) for v in by.values() for (a, b) in v for (c, d) in v if len({a, b, c, d}) == 4]
    return allsol, Q


def part12():
    print("(1),(2) counts for the additive energy")
    for r in range(2, 6):
        allsol, Q = solutions(r)
        assert allsol == 6 ** r
        assert len(Q) == 6 ** r - 2 * 4 ** r + 2 ** r
        deg = {}
        for q in Q:
            for x in q:
                deg[x] = deg.get(x, 0) + 1
        assert len(set(deg.values())) == 1 and len(deg) == 2 ** r
        d0 = next(iter(deg.values()))
        assert d0 == 4 * len(Q) // 2 ** r and d0 <= 4 * 3 ** r
        # group by point sets
        cls = {}
        for q in Q:
            k = frozenset(q)
            cls[k] = cls.get(k, 0) + 1
        keys = list(cls)
        masks = [sum(1 << x for x in k) for k in keys]
        mult = [cls[k] for k in keys]
        cnt = [0] * 5
        for i, mi in enumerate(masks):
            for j, mj in enumerate(masks):
                c = (mi & mj).bit_count()
                cnt[c] += mult[i] * mult[j]
        n1, n2, n34 = cnt[1], cnt[2], cnt[3] + cnt[4]
        ok = n1 <= 16 * 18 ** r and n2 <= 144 * 12 ** r and n34 <= 96 * 6 ** r
        print(f"  r={r}: |Q|={len(Q)}, per point {d0} (<= {4 * 3 ** r}); pairs sharing 1: {n1} <= {16 * 18 ** r}; 2: {n2} <= {144 * 12 ** r};"
              f" 3 or 4: {n34} (3: {cnt[3]}) <= {96 * 6 ** r}  {'ok' if ok else 'VIOLATED'}")
        for alpha in (0.72, 0.85, 0.95):
            de = 2 ** (-(1 - alpha) * r)
            var = (n1 * (de ** 7 - de ** 8) + n2 * (de ** 6 - de ** 8) + cnt[3] * (de ** 5 - de ** 8) + cnt[4] * (de ** 4 - de ** 8))
            bound = 16 * 18 ** r * de ** 7 + 144 * 12 ** r * de ** 6 + 96 * 6 ** r * de ** 4
            assert var <= bound
    # |Q| >= 6^r/2 for r >= 4
    assert all(6 ** r - 2 * 4 ** r >= 6 ** r / 2 for r in range(4, 60)) and 6 ** 3 - 2 * 4 ** 3 < 6 ** 3 / 2
    print("  |Q| >= 6^r/2 holds for r >= 4 (the lower bound 6^r - 2*4^r fails to give it for r = 3)")


def part2b():
    print("(2b) exponents: the three terms of Var/(E X)^2 at r=200 and the growth rate 3*4^alpha/8")
    for alpha in (0.7076, 0.75, 0.9, 0.99):
        t = [64 * 2.0 ** (-alpha * 200), 576 * (4 ** (1 - alpha) / 3) ** 200, 384 * (16 ** (1 - alpha) / 6) ** 200]
        print(f"  alpha={alpha}: terms {t[0]:.2e} {t[1]:.2e} {t[2]:.2e}   3*4^alpha/8 = {3 * 4 ** alpha / 8:.5f}")
    print(f"  log_4(8/3) = {math.log(8 / 3) / math.log(4):.6f}")


def part3():
    print("(3) Hilbert cubes with nonzero d_i in {0,1}^r")
    for r in range(1, 5):
        pts = set(itertools.product((0, 1), repeat=r))
        dirs = [d for d in itertools.product((-1, 0, 1), repeat=r) if any(d)]
        level = [(a, (), frozenset([a])) for a in pts]
        k = 0
        while level:
            print(f"  r={r} k={k}: {len(level)} cubes (a;d_1..d_k) <= (2k+2)^r = {(2 * k + 2) ** r}")
            assert len(level) <= (2 * k + 2) ** r
            for (a, ds, H) in level:
                assert len(H) == 2 ** k
                for i in range(r):
                    assert sum(1 for d in ds if d[i] != 0) <= 1
            new = []
            for (a, ds, H) in level:
                for d in dirs:
                    H2 = {tuple(x + y for x, y in zip(h, d)) for h in H}
                    if H2 <= pts:
                        new.append((a, ds + (d,), frozenset(H | H2)))
            level = new
            k += 1


def part4():
    print("(4) three points of {0,1}^r on a line")
    for r in range(1, 7):
        pts = list(itertools.product((0, 1), repeat=r))
        bad = 0
        for x, y in itertools.combinations(pts, 2):
            d = [b - a for a, b in zip(x, y)]
            for z in pts:
                if z in (x, y):
                    continue
                e = [b - a for a, b in zip(x, z)]
                # z-x parallel to y-x ?
                if all(d[i] * e[j] == d[j] * e[i] for i in range(r) for j in range(i)):
                    bad += 1
        print(f"  r={r}: collinear triples {bad}")
        assert bad == 0


def part5():
    print("(5) progressions of integers and phi({0,1}^r)")
    for (r, W, D) in ((4, 50, 12), (5, 42, 10), (6, 26, 6)):
        N = [W ** j for j in range(r)]
        S = sorted(sum(b * n for b, n in zip(m, N)) for m in itertools.product((0, 1), repeat=r))
        Sset = set(S)
        worst = 0
        # a progression with at most D terms through two points x<y of S has difference dividing y-x with quotient < D
        for x, y in itertools.combinations(S, 2):
            for q in range(1, D):
                if (y - x) % q == 0:
                    d = (y - x) // q
                    pos = [j for j in range(-D + 1, D) if x + j * d in Sset]
                    # the largest number of points in a window of D consecutive terms
                    for st in pos:
                        worst = max(worst, sum(1 for j in pos if st <= j < st + D))
        print(f"  r={r} W={W}: progressions with at most {D} terms meet phi(cube) in at most {worst} points;"
              f" the interval [0,{S[-1]}] contains all {len(S)} points")
        assert worst <= 2


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    part12()
    part2b()
    part3()
    part4()
    part5()
    print("ALL OK")
