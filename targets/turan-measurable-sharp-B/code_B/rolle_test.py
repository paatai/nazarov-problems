# Curated by Paata Ivanisvili
# Rolle-type inequality for outer arguments?  Osc(f) <= Osc(f' - i mu f) + 1, Osc = osc(v_f)/pi, v_f = argument of the outer part.
# Tested on trigonometric polynomials f(w) = sum_k c_k w^k (dense, random), f' - i mu f <-> (k - mu) c_k, mu real (any), f normalised with a real zero
# (the constant C is the extremal parameter for mu = 0).
import sys, time
import numpy as np


def outer_v(co, w):
    co = np.array(co, complex)
    nz = np.nonzero(np.abs(co) > 1e-11 * np.abs(co).max())[0]
    co = co[nz[0]:nz[-1] + 1]
    if len(co) == 1:
        return np.zeros(len(w)), np.array([])
    r = np.roots(co[::-1])
    b = np.abs(r)
    r = np.where(b < 1, 1 / np.conj(r), r)
    return np.angle(1 - w[:, None] / r[None, :]).sum(axis=1), r


def pts(rs):
    x = [np.linspace(0, 2 * np.pi, 240, endpoint=False) + 1e-4]
    for r in rs:
        if len(r) == 0:
            continue
        ph = np.angle(r); g = np.maximum(np.abs(np.abs(r) - 1), 1e-7)
        for s in (1, -1):
            for f in (0.5, 2, 8):
                x.append(ph + s * g * f)
    return np.exp(1j * np.concatenate(x))


def test(N, tmax, seed, sparse=None):
    rng = np.random.default_rng(seed)
    t0 = time.time(); k = 0
    worst = {}
    while time.time() - t0 < tmax:
        k += 1
        co = (rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)) * np.exp(rng.normal(size=N + 1) * rng.choice([0.3, 1.5]))
        if sparse:
            mask = np.zeros(N + 1, bool); mask[rng.choice(N + 1, sparse, replace=False)] = True; mask[0] = mask[N] = True
            co = co * mask
        j0 = rng.integers(0, N + 1)
        # choose the coefficient j0 so that f has a real zero at t=0 (w=1)
        co[j0] = 0; co[j0] = -co.sum()
        for name, mu in (('mu=j0 (term removed)', j0), ('mu=0', 0), ('mu=N', N), ('mu random', rng.uniform(-1, N + 1))):
            cq = co * (np.arange(N + 1) - mu)
            _, r1 = outer_v(co, np.array([1.0 + 0j])); _, r2 = outer_v(cq, np.array([1.0 + 0j]))
            w = pts((r1, r2))
            vf, _ = outer_v(co, w); vq, _ = outer_v(cq, w)
            g = (vf.max() - vf.min() - vq.max() + vq.min()) / np.pi
            if name not in worst or g > worst[name][0]:
                worst[name] = (g, (vf.max() - vf.min()) / np.pi, (vq.max() - vq.min()) / np.pi)
    print('N', N, 'sparse', sparse, 'tests', k)
    for a, b in worst.items():
        print('    %-24s max[Osc f - Osc q] = %.4f  (Osc f %.4f, Osc q %.4f)' % (a, *b))
    sys.stdout.flush()


if __name__ == '__main__':
    for N, sp in ((2, None), (3, None), (5, None), (8, None), (8, 4), (14, 4)):
        test(N, 12, N, sp)
