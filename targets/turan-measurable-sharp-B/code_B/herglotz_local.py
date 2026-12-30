# Curated by Paata Ivanisvili
# Stress test of (H'): hill climbing over the n-1 real zeros t_i (extremal family) and random sparse exponents, larger n.
# Records the best value of osc v_p / pi - (n-1) (claim: <= 0) separately for coalesced and for spread zero configurations.
import sys, time
import numpy as np
from herglotz_real import osc_from


def spread(t, d):
    """diameter of the zero set on the circle in units of the natural scale 2 pi / degree"""
    s = np.sort(np.mod(t, 2 * np.pi))
    g = np.diff(np.concatenate([s, [s[0] + 2 * np.pi]]))
    return (2 * np.pi - g.max()) * d[-1] / (2 * np.pi)


def climb(d, t, rng, it=60):
    cur = osc_from(d, t)
    if cur is None:
        return None
    st = 0.3
    n = len(t) + 1
    for _ in range(it):
        t2 = t + rng.normal(size=n - 1) * st * (rng.random(n - 1) < 0.5)
        c2 = osc_from(d, t2)
        if c2 is not None and c2[0] > cur[0]:
            t, cur = t2, c2
        else:
            st *= 0.93
    return cur, t


if __name__ == '__main__':
    seed = int(sys.argv[1]); tmax = float(sys.argv[2])
    rng = np.random.default_rng(seed)
    for n, D in ((3, 9), (4, 12), (5, 14), (6, 18), (8, 24), (10, 24)):
        t0 = time.time()
        best = {'coalesced': (-9,), 'spread': (-9,)}
        k = 0
        while time.time() - t0 < tmax:
            k += 1
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            d = d // np.gcd.reduce(d[1:])
            r = climb(d, rng.uniform(0, 2 * np.pi, n - 1), rng)
            if r is None:
                continue
            cur, t = r
            s = spread(t, d)
            key = 'coalesced' if s < 1.0 else 'spread'
            if cur[0] - (n - 1) > best[key][0]:
                best[key] = (cur[0] - (n - 1), round(float(s), 3), list(map(int, d)), np.round(np.sort(np.mod(t, 2 * np.pi)), 3).tolist(), cur[2:])
        print('n %d D %d runs %d' % (n, D, k))
        for key in best:
            print('   ', key, best[key])
        sys.stdout.flush()
