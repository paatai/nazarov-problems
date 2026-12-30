# Curated by Paata Ivanisvili
# Is osc( v_q - v_p ) <= pi for q = w P' - d_j P (removes the j-th term)?  v = argument of the outer part on the unit circle.
import sys, time
import numpy as np
from herglotz_real import coeffs


def outer_arg(co, w):
    co = np.array(co, complex)
    # strip zero leading/trailing coefficients
    nz = np.nonzero(np.abs(co) > 1e-12 * np.abs(co).max())[0]
    co = co[nz[0]:nz[-1] + 1]
    r = np.roots(co[::-1])
    a = np.abs(r)
    r = np.where(a < 1, 1 / np.conj(r), r)
    return np.angle(1 - w[:, None] / r[None, :]).sum(axis=1), r


def test(n, D, tmax, seed, realz):
    rng = np.random.default_rng(seed)
    t0 = time.time()
    best = {}
    k = 0
    while time.time() - t0 < tmax:
        k += 1
        d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
        if realz:
            c, cond = coeffs(d, rng.uniform(0, 2 * np.pi, n - 1))
            if cond < 1e-8:
                continue
        else:
            c = (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.exp(rng.normal(size=n))
        co = np.zeros(D + 1, complex)
        co[d] = c
        co = co[:d[-1] + 1]
        w = np.exp(1j * (np.linspace(0, 2 * np.pi, 700, endpoint=False) + 1e-4))
        vp, r = outer_arg(co, w)
        for j, name in ((0, 'remove lowest'), (n - 1, 'remove top')) + (((n // 2), 'remove middle'),):
            cq = co * (np.arange(len(co)) - d[j])
            vq, rq = outer_arg(cq, w)
            o = (vq - vp).max() - (vq - vp).min()
            if o > best.get(name, (0,))[0]:
                best[name] = (o, d)
    print('n', n, 'D', D, 'real zeros' if realz else 'generic', 'tries', k, {a: (round(b[0] / np.pi, 4), list(map(int, b[1]))) for a, b in best.items()})
    sys.stdout.flush()


if __name__ == '__main__':
    for n, D in ((2, 1), (3, 3), (3, 8), (4, 9), (5, 5), (5, 12)):
        for rz in (False, True):
            test(n, D, 6, 10 * n + D, rz)
