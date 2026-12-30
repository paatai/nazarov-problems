# Curated by Paata Ivanisvili
# Random test of positive definiteness; the matrix is normalized by its own diagonal entries.
import numpy as np, sys
from mat import matrix, normal
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def run(name, mode, a, om, s):
    w = (9, None); neg = 0; hmin = 9
    for i in range(0, len(a), 20000):
        M, H = matrix(s[i:i+20000], mode, a[i:i+20000], om[i:i+20000]); e = normal(M); j = int(np.nanargmin(e)); neg += int((e <= 0).sum()+np.isnan(e).sum()); hmin = min(hmin, (H > 0).min())
        if e[j] < w[0]: w = (e[j], (mode, a[i+j], om[i+j], s[i+j]))
    print('%-34s n=%7d  not positive: %d  H>0: %s  smallest eigenvalue (normalized) %.3e at %s' % (name, len(a), neg, bool(hmin), w[0], ' '.join('%.5g' % v if not isinstance(v, str) else v for v in w[1])), flush=True); return w
n = int(sys.argv[2]) if len(sys.argv) > 2 else 60000
S = lambda k: np.where(rng.random(k) < .3, rng.choice([1.333, 1.4], k), rng.uniform(1.333, 1.4, k)); O = lambda k: np.where(rng.random(k) < .1, rng.choice([0, np.pi], k), rng.uniform(0, np.pi, k))
if __name__ == '__main__':
    run('near x, r in [1e-3, .4]', 'x', np.exp(rng.uniform(np.log(1e-3), np.log(.4), n)), O(n), S(n))
    run('near x, r in [1e-25, 1e-3]', 'x', np.exp(rng.uniform(np.log(1e-25), np.log(1e-3), n)), O(n), S(n))
    run('near 0, |p| in [1e-3, .4]', 'o', np.exp(rng.uniform(np.log(1e-3), np.log(.4), n)), O(n), S(n))
    run('near 0, |p| in [1e-25, 1e-3]', 'o', np.exp(rng.uniform(np.log(1e-25), np.log(1e-3), n)), O(n), S(n))
    run('|p| in [2.5, 1e3]', 'o', np.exp(rng.uniform(np.log(2.5), np.log(1e3), n)), O(n), S(n))
    run('|p| in [1e3, 1e25]', 'o', np.exp(rng.uniform(np.log(1e3), np.log(1e25), n)), O(n), S(n))
    x, y = rng.uniform(-3, 3, 2*n), rng.uniform(0, 3, 2*n); run('rectangle [-3,3]x[0,3]', 'o', np.hypot(x, y), np.arctan2(y, x), S(2*n))
    run('close to the circle |p| = 1', 'o', 1+rng.normal(size=n)*10.**rng.uniform(-6, -1, n), rng.uniform(1e-3, np.pi, n), S(n))
