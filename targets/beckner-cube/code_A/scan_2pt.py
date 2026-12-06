"""Scan the cube two-point inequality (8) (N=1, x=1) for M_p. Evidence only."""
import sys
import numpy as np
from scipy.optimize import minimize
from fastM import FastM

rng = np.random.default_rng(0)


def scan(p, nsamp=4000):
    fm = FastM(p)
    best = (np.inf, None)
    for _ in range(nsamp):
        y = rng.uniform(0, 4) ** 1.5
        a = rng.uniform(0, 1)
        b = rng.uniform(-4, 4)
        try:
            e = fm.E(y, a, b)
        except Exception:
            continue
        sc = (a * a + b * b) ** 2
        val = e / max(sc, 1e-300)
        if e < best[0]:
            best = (e, (y, a, b), val)
    return fm, best


def null_dir(fm, y):
    A = fm.hess(1.0, y)
    w, V = np.linalg.eigh(A)
    return w, V[:, np.argmax(w)]  # eigenvalue closest to 0 (A <= 0, so the max eigenvalue)


if __name__ == '__main__':
    ps = [float(s) for s in sys.argv[1:]] or [1.2, 1.3, 1.4, 1.45, 1.55, 1.6, 1.75, 1.9]
    for p in ps:
        fm, best = scan(p, 1500)
        print('p=%.3f  global random min E = %.3e at (y,a,b)=%s' % (p, best[0], np.round(best[1], 4)))
        for y in [0.2, 0.5, 1.0, 2.0, 5.0]:
            w, v = null_dir(fm, y)
            out = []
            for eps in [0.2, 0.1, 0.05, 0.025]:
                a, b = eps * v
                if a < 0:
                    a, b = -a, -b
                if a > 1:
                    continue
                e = fm.E(y, a, b)
                out.append('%.2e:%.4e' % (eps, e / eps ** 4))
            print('   y=%.2f eig(A)=%s  null v=%s  E/eps^4: %s' % (y, np.round(w, 6), np.round(v, 4), ' '.join(out)))
