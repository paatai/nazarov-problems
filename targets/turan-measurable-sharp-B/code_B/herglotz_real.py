# Curated by Paata Ivanisvili
# Test of (H') on the extremal family: p in span{w^{d_j}} with n-1 prescribed zeros on the unit circle.
# v = argument of the outer part; claim  osc v <= pi (n-1).
import sys, time
import numpy as np


def coeffs(d, t):
    A = np.exp(1j * np.outer(t, d))
    u, s, vh = np.linalg.svd(A)
    return vh[-1].conj(), s[-1] / s[0]


def osc_from(d, t, details=False):
    c, cond = coeffs(d, t)
    if cond < 1e-9:
        return None
    co = np.zeros(d[-1] + 1, complex)
    co[d] = c
    if abs(co[0]) < 1e-10 or abs(co[-1]) < 1e-10:
        return None
    r = np.roots(co[::-1])
    a = np.abs(r)
    on = np.abs(a - 1) < 1e-6
    nin = int(((a < 1) & ~on).sum())
    nout = int(((a > 1) & ~on).sum())
    r = np.where(a < 1, 1 / np.conj(r), r)
    ph = np.angle(r)
    off = np.concatenate([ph + s * f for s in (1, -1) for f in (3e-5, 1e-3, 1e-2)] + [np.linspace(0, 2 * np.pi, 160)])
    w = np.exp(1j * off)
    v = np.angle(1 - w[:, None] / r[None, :]).sum(axis=1)
    o = (v.max() - v.min()) / np.pi
    return (o, np.abs(v).max() / np.pi, int(on.sum()), nin, nout)


def run(n, D, seed, tmax):
    rng = np.random.default_rng(seed)
    b = (0,)
    b1 = (0,)
    t0 = time.time()
    k = 0
    mixed = 0
    while time.time() - t0 < tmax:
        k += 1
        d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
        d = d // np.gcd.reduce(d[1:])
        mode = rng.integers(0, 3)
        if mode == 0:
            t = rng.uniform(0, 2 * np.pi, n - 1)
        elif mode == 1:
            t = rng.normal(size=n - 1) * np.exp(rng.uniform(np.log(0.03), 0.5))
        else:
            t = rng.choice(rng.uniform(0, 2 * np.pi, 2), n - 1) + rng.normal(size=n - 1) * 0.05
        # small hill climbing
        cur = osc_from(d, t)
        if cur is None:
            continue
        st = 0.3
        for it in range(25):
            t2 = t + rng.normal(size=n - 1) * st * (rng.random(n - 1) < 0.6)
            c2 = osc_from(d, t2)
            if c2 is not None and c2[0] > cur[0]:
                t, cur = t2, c2
            else:
                st *= 0.88
        if cur[3] > 0 and cur[4] > 0:
            mixed += 1
        if cur[0] > b[0]:
            b = (cur[0], d, np.round(np.mod(t, 2 * np.pi), 3), cur[2:])
        if cur[1] > b1[0]:
            b1 = (cur[1], d, cur[2:])
    print('n %d deg<=%d runs %d (zeros on both sides in %d): max osc/pi %.5f (claim <= %d) at d=%s t=%s (on,in,out)=%s ; max|v|/pi %.4f (n-1)/2=%.1f' % (n, D, k, mixed, b[0], n - 1, b[1], b[2], b[3], b1[0], (n - 1) / 2))
    sys.stdout.flush()


if __name__ == '__main__':
    tm = float(sys.argv[1]) if len(sys.argv) > 1 else 15
    for n, D in ((3, 6), (3, 20), (3, 60), (4, 8), (4, 25), (5, 10), (5, 30), (6, 14), (7, 20)):
        run(n, D, n * 1000 + D, tm)
