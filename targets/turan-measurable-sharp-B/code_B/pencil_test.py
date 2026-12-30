# Curated by Paata Ivanisvili
# Pencil p = f - zeta q, q in span(Lambda minus top), f in span(Lambda minus lowest), q and f with common real zeros t_2..t_m, p with the additional real zero t_1.
# Is osc(v_p - v_q) <= pi ?  Is osc(v_p) <= pi + max(osc v_q, osc v_f) ?
import sys, time
import numpy as np
from herglotz_real import coeffs


def outer(d, c, w):
    N = d[-1] - d[0]
    co = np.zeros(N + 1, complex)
    co[np.array(d) - d[0]] = c
    if N == 0:
        return np.zeros(len(w)), np.array([])
    r = np.roots(co[::-1])
    b = np.abs(r)
    r = np.where(b < 1, 1 / np.conj(r), r)
    return np.angle(1 - w[:, None] / r[None, :]).sum(axis=1), r


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    for n, D in ((3, 3), (3, 8), (4, 6), (4, 14), (5, 10)):
        t0 = time.time()
        b = dict(pq=(0, None), pf=(0, None), gain=(0, None), both=(0, None))
        k = 0
        while time.time() - t0 < 15:
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            t = rng.uniform(0, 2 * np.pi, n - 1)
            if rng.random() < 0.5:
                t = rng.normal(size=n - 1) * rng.choice([0.1, 0.5, 1.0])
            c, cond = coeffs(d, t)
            cq, cond2 = coeffs(d[:-1], t[1:])
            cf, cond3 = coeffs(d[1:], t[1:])
            if min(cond, cond2, cond3) < 1e-8 or np.abs(c).min() < 1e-8 or np.abs(cq).min() < 1e-8 or np.abs(cf).min() < 1e-8:
                continue
            k += 1
            x = np.concatenate([np.linspace(0, 2 * np.pi, 500, endpoint=False) + 1e-4] + [t + s for s in (-1e-4, 1e-4, -1e-2, 1e-2)])
            w = np.exp(1j * x)
            vp, _ = outer(d, c, w)
            vq, _ = outer(d[:-1], cq, w)
            vf, _ = outer(d[1:], cf, w)
            o = lambda v: (v.max() - v.min()) / np.pi
            for name, val in (('pq', o(vp - vq)), ('pf', o(vp - vf)), ('gain', o(vp) - max(o(vq), o(vf))), ('both', min(o(vp - vq), o(vp - vf)))):
                if val > b[name][0]:
                    b[name] = (val, (list(map(int, d)), np.round(t, 3)))
        print('n', n, 'D', D, 'tests', k)
        for name in b:
            print('    ', name, round(float(b[name][0]), 4), b[name][1])
        sys.stdout.flush()
