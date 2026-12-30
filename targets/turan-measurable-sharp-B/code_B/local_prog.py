# Curated by Paata Ivanisvili
# Local optimization started from (small perturbations of) the best progression and other progressions that are local maxima in h.
import sys, time
import numpy as np
from core import extremal, logK_poly, progression, u_values
from optlam import safe, optimize, best_progression


def local_maxima(n, ivs, x, hmin, hmax, m=240):
    hs = np.exp(np.linspace(np.log(hmin), np.log(hmax), m))
    v = np.array([safe(progression(n, h), ivs, x, False)['logK'] for h in hs])
    idx = [i for i in range(1, m - 1) if v[i] >= v[i - 1] and v[i] >= v[i + 1]]
    idx.sort(key=lambda i: -v[i])
    return [(v[i], hs[i]) for i in idx], (hs, v)


def run(name, n, ivs, x, seed=0, nper=2, top=3):
    rng = np.random.default_rng(seed)
    pts = [x] + [e for iv in ivs for e in iv]
    T = max(pts) - min(pts)
    c = 1.0 / (2 * (n - 1))
    lp = logK_poly(n, ivs, x, 200 + 60 * n)
    loc, _ = local_maxima(n, ivs, x, T / 6, 20 * T)
    print('== %s n=%d E=%s x=%.3f T=%.3f log(4T/|E|)=%.4f poly %.4f' % (name, n, [tuple(float(np.round(i, 3)) for i in iv) for iv in ivs], x, T, np.log(4 * T / sum(b - a for a, b in ivs)), lp * c))
    for v, h in loc[:top]:
        best = None
        for t in range(nper):
            eps = [1e-4, 2e-2, 5e-2][t % 3]
            lam0 = np.array(progression(n, h)) + rng.normal(size=n) * eps * 2 * np.pi / h
            vv, lam, it = optimize(np.sort(lam0), ivs, x, maxiter=400)
            if best is None or vv > best[0]:
                best = (vv, lam, it, eps)
        g = np.diff(best[1]) * h / (2 * np.pi)
        print('  prog h=%.4f value %.5f ; after optimization %.5f (gain %.2e) it %d gaps %s' % (h, v * c, best[0] * c, (best[0] - v) * c, best[2], np.round(g, 3)))
        sys.stdout.flush()


if __name__ == '__main__':
    for n in (8, 14):
        run('unequal, middle', n, [(-1.6, -1.0), (0.7, 1.0)], 0.0)
        run('unequal, middle, x off', n, [(-1.6, -1.0), (0.7, 1.0)], -0.3)
        run('three', n, [(-1.6, -1.2), (1.0, 1.4), (3.1, 3.4)], 0.0)
        run('three one-sided', n, [(1.0, 1.4), (2.3, 2.7), (4.1, 4.4)], 0.0)
