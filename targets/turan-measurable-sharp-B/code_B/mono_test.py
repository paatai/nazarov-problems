# Curated by Paata Ivanisvili
# p = V_Lambda(t; t_1..t_m) (m = n-1 real zeros), v_p(a) = argument at a of the outer part (normalised to 0 at the centre / at +i infinity).
# Is v_p(a) decreasing in each t_i in (a, a+2 pi) (integer exponents), i.e. does it increase when a real zero approaches a from the right?
import sys, time
import numpy as np
from herglotz_real import coeffs


def vat(d, t, a):
    c, cond = coeffs(d, np.array(t))
    if cond < 1e-7:
        return None
    co = np.zeros(d[-1] + 1, complex)
    co[d] = c
    if abs(co[0]) < 1e-9 or abs(co[-1]) < 1e-9:
        return None
    r = np.roots(co[::-1])
    b = np.abs(r)
    r = np.where(b < 1, 1 / np.conj(r), r)
    w = np.exp(1j * np.atleast_1d(a))
    return np.angle(1 - w[:, None] / r[None, :]).sum(axis=1)


if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for n, D in ((3, 3), (3, 7), (4, 5), (4, 12), (5, 9)):
        bad = 0; tot = 0; worst = 0; ex = None; t0 = time.time()
        while time.time() - t0 < 14:
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            d = d // np.gcd.reduce(d[1:])
            span = rng.choice([0.5, 2.0, 6.0])
            t = np.sort(rng.uniform(0.05, min(span, 2 * np.pi - 0.05), n - 1))
            i = rng.integers(0, n - 1)
            e = 1e-4
            tp = t.copy(); tp[i] += e
            v0 = vat(d, t, 0.0); v1 = vat(d, tp, 0.0)
            if v0 is None or v1 is None:
                continue
            der = (v1 - v0)[0] / e
            tot += 1
            if der > 1e-3:
                bad += 1
                if der > worst:
                    worst = der; ex = (d, t, i, v0[0] / np.pi)
        print('n', n, 'D', D, 'tests', tot, 'increasing (bad) cases', bad, 'worst', worst, ex)
        sys.stdout.flush()
