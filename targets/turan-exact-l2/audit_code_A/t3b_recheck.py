# Curated by Paata Ivanisvili
# Hostile audit A: recheck of the value 1.0000465 that the double precision conic solver returned in part (2) of t3_theorem2.py.
# For n = 2 the problem  min over q=1+x t of max over a in the grid of r(a) = int_a^1|q|^2/int_a^1|p|^2  is solved here in high precision:
# r_a(x) = A_a |x|^2 + 2 B_a Re x + C_a is a convex quadratic in x (same centre direction: only Re x matters, Im x = 0 is optimal), so the
# minimum of the maximum over finitely many a is found by ternary search in exact ball arithmetic.  Compared with (i) the explicit q (A4), (ii) the solver.
# usage: t3b_recheck.py seed_of_the_run trials_part1 trials_part2     (replays the random stream of t3_theorem2.py)
import sys, random
from flint import acb, arb, ctx, fmpq
import numpy as np
import t3_theorem2 as T
ctx.dps = 80


def coeffs(a, lam, cf):
    P = T.int_p2(lam, cf, arb(a), arb(1)); a = arb(a)
    return (1 - a**3) / 3 / P, (1 - a**2) / 2 / P, (1 - a) / P          # A, B, C


def minimax(tab):
    f = lambda x: max((A * x * x + 2 * B * x + C for A, B, C in tab), key=lambda z: float(z.mid()))
    lo, hi = fmpq(-50), fmpq(50)
    for _ in range(160):
        m1 = lo + (hi - lo) / 3; m2 = hi - (hi - lo) / 3
        m1 = fmpq(int(round(float(m1) * 2**60)), 2**60) if (hi - lo) > fmpq(1, 2**40) else m1
        m2 = fmpq(int(round(float(m2) * 2**60)), 2**60) if (hi - lo) > fmpq(1, 2**40) else m2
        if (hi - lo) < fmpq(1, 2**45): break
        if f(arb(m1)) < f(arb(m2)): hi = m2
        else: lo = m1
    x = arb((lo + hi) / 2)
    return x, f(x)


if __name__ == '__main__':
    seed, t1, t2 = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    # replay the random stream of part 1 without the computations
    for t in range(t1):
        n = rng.choice([2, 3, 4, 5]); b = rng.choice([0.5, 1.0, 2.0]); T.rand_p(rng, n, b)
    grid = [i / 25 for i in range(25)] + [0.98, 0.99, 0.995]
    grid = [T.rat(a, 2**20) for a in grid]
    top = []; mx = {}
    for t in range(t2):
        n = rng.choice([2, 3]); lam, cf, typ, kind = T.rand_p(rng, n, 1.0)
        if n != 2: continue
        p0 = sum(cf, acb(0)); cf = [c / p0 for c in cf]
        tab = [coeffs(a, lam, cf) for a in grid]
        x, v = minimax(tab)
        q = T.explicit_q(lam, cf, fmpq(1)); e = max((T.int_q2(q, arb(a), arb(1)) / T.int_p2(lam, cf, arb(a), arb(1)) for a in grid), key=lambda z: float(z.mid()))
        top.append((float(v.mid()), v, e, [float(l.real.mid()) for l in lam], typ, kind))
    top.sort(key=lambda r: -r[0])
    print('largest exact minimax values (n=2, same random stream):')
    for r in top[:6]:
        print('   minimax = %s, 1 - minimax = %s ; max ratio of the explicit q = %.12f ; lambda = %s %s %s' % (r[1].str(12, radius=False), (1 - r[1]).str(5), float(r[2].mid()), np.round(r[3], 4), r[4], r[5]))
    print('all minimax values < 1:', all(r[1] < 1 for r in top), ' (', len(top), 'instances )')
