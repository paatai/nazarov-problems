"""Numerical test of the identity c_p - c_a = J0(W, h*) (Lemma R1) on random admissible polygons,
including small ell, slanted strips and vertical left sides; plus a random search that the value never
exceeds the conjectured kappa. Evidence only."""
import random
import mpmath as mp
from geom import polygon_from_profiles, value_polygon, value_via_reduction, check_admissible

mp.mp.dps = 30
random.seed(7)


def random_Q(m):
    xs = sorted(set([-1.0, 0.0] + [random.uniform(-1, 0) for _ in range(m)]))
    n = len(xs) - 1
    ell = 10 ** random.uniform(-1.5, 3.5)
    k = random.uniform(-3, 3) * ell  # strip slope, can be large
    # slopes of Up: nonincreasing, ending >= k ; slopes of Lo: nondecreasing, ending <= k
    su = sorted([k + abs(random.gauss(0, 1)) * ell * random.choice([0, 0.3, 1, 3]) for _ in range(n)], reverse=True)
    sl = sorted([k - abs(random.gauss(0, 1)) * ell * random.choice([0, 0.3, 1, 3]) for _ in range(n)])
    up = [0.0] * (n + 1)
    lo = [0.0] * (n + 1)
    up[-1] = ell
    lo[-1] = 0.0
    for i in reversed(range(n)):
        up[i] = up[i + 1] - su[i] * (xs[i + 1] - xs[i])
        lo[i] = lo[i + 1] - sl[i] * (xs[i + 1] - xs[i])
    if up[0] < lo[0]:
        return None
    return [mp.mpf(x) for x in xs], [mp.mpf(u) for u in up], [mp.mpf(l) for l in lo]


if __name__ == "__main__":
    maxdiff = 0
    best = -1
    cnt = 0
    while cnt < 3000:
        r = random_Q(random.randint(0, 6))
        if r is None:
            continue
        xs, up, lo = r
        if not check_admissible(xs, up, lo):
            continue
        cnt += 1
        V = polygon_from_profiles(xs, up, lo)
        v1 = value_polygon(V)
        v2 = value_via_reduction(xs, up, lo)
        maxdiff = max(maxdiff, abs(v1 - v2))
        best = max(best, v1)
    print("tested", cnt, "max |direct - reduction| =", mp.nstr(maxdiff, 5), " best value seen", mp.nstr(best, 10))
