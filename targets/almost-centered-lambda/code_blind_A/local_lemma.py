# Curated by Paata Ivanisvili
"""Sanity check of Lemma 1 (blind reconstruction A) for n = 1, K = [-1,1].  Not part of the proof.

For functions 0 <= f <= b on a fine grid we compute
   Gam = int_{[-16,16]} (M_lam f - f) dx,      V = mean oscillation of f on [-5,5],      q = Gam * b / (lam^2 V^2).
The proof gives Gam >= c lam^2 V^2/b (as long as this is <= c V), so q must stay bounded below when lam -> 0; for smooth concave
functions q must stay bounded above as well (the order lam^2 is right).  Discrete maximal operator: means over all intervals of the grid
with centre a, |x-a| <= lam r (this can only be smaller than M_lam f).
"""
import numpy as np
from scipy.ndimage import maximum_filter1d

DX = 0.004
X = np.arange(-40, 40 + DX / 2, DX)
IN16, IN5 = np.abs(X) <= 16, np.abs(X) <= 5


def maximal(f, lam):
    c = np.concatenate([[0.0], np.cumsum(f)])
    n = len(f)
    best = f.copy()
    ks = np.unique(np.round(np.exp(np.linspace(0, np.log(12 / DX), 160))).astype(int))
    i = np.arange(n)
    for k in ks:                                    # interval of 2k+1 grid cells, r = (k+1/2) DX
        lo, hi = np.maximum(i - k, 0), np.minimum(i + k + 1, n)
        m = (c[hi] - c[lo]) / (2 * k + 1)
        w = int(np.floor(lam * (k + .5) + 1e-9))
        best = np.maximum(best, maximum_filter1d(m, 2 * w + 1, mode='nearest') if w else m)
    return best


def q(f, lam):
    g = maximal(f, lam)
    gam = np.sum((g - f)[IN16]) * DX
    v = np.mean(np.abs(f[IN5] - f[IN5].mean()))
    return gam * f.max() / (lam ** 2 * v ** 2), gam, v


def main():
    rng = np.random.default_rng(0)
    lams = (0.4, 0.2, 0.1, 0.05)
    fam = {
        # smooth and concave on [-28,28] (all intervals used stay there): q must converge to a positive limit
        'parabola 1-(x/40)^2': 1 - (X / 40) ** 2,
        'parabola 1-((x-8)/50)^2': 1 - ((X - 8) / 50) ** 2,
        'cos(x/25)': np.cos(X / 25),
        # not smooth or not concave: larger gain
        'tent 1-|x|/40': 1 - np.abs(X) / 40,
        'step: 1 for x<0, 1/2 for x>0': np.where(X < 0, 1.0, .5),
        '1+sin(40 x)/2': 1 + .5 * np.sin(40 * X),
        'white noise in [0,1]': rng.random(len(X)),
        'random blocks of length 1': np.repeat(rng.random(81), int(round(1 / DX)))[:len(X)],
    }
    print('q = Gam b/(lam^2 V^2) for lam =', lams)
    for name, f in fam.items():
        print('  %-34s' % name, '  '.join('%9.1f' % q(np.maximum(f, 0), l)[0] for l in lams), flush=True)
    print('  limits for the two parabolas by the second order expansion (int_{-16}^{16} 3 (x-c)^2/a^2 dx * b/V^2):')
    for c, a in ((0, 40), (8, 50)):
        f = 1 - ((X - c) / a) ** 2
        v = np.mean(np.abs(f[IN5] - f[IN5].mean()))
        # gain at x: max_r (lam r |f'| - r^2 |f''|/6) = 3 lam^2 f'^2/(2 |f''|) = 3 lam^2 (x-c)^2/a^2
        print('     c=%g a=%g: %.1f' % (c, a, np.sum(3 * (X[IN16] - c) ** 2 / a ** 2) * DX * f.max() / v ** 2))
    res = {l: [] for l in lams}
    while len(res[lams[0]]) < 40:                    # random smooth concave functions, some with an oscillating perturbation
        a, b = rng.normal(0, .15, 5), rng.normal(0, 1, 5)
        f = -np.log(np.sum(np.exp(np.outer(a, X) + b[:, None]), axis=0))
        f = f - f[np.abs(X) <= 28].min() + rng.random()
        f = np.maximum(f, 0)
        if rng.random() < .3:
            f = np.maximum(f + .05 * rng.random() * np.sin(rng.uniform(.5, 5) * X), 0)
        for l in lams:
            res[l].append(q(f, l)[0])
    print('  smallest q over 40 random functions ', '  '.join('%9.1f' % min(res[l]) for l in lams))


if __name__ == '__main__':
    main()
