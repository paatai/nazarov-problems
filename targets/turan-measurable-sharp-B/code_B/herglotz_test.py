# Curated by Paata Ivanisvili
# Test of the statement (H'): for a polynomial P(w) = sum_{j=1}^n c_j w^{d_j} with n terms (sparse, integer exponents 0=d_1<...<d_n)
# let P~ be the polynomial with the same modulus on the unit circle and no zeros in the open disc (zeros reflected), P~(0)>0.
# Claims:  osc_{|w|=1} arg P~ <= pi (n-1)     and    |arg P~| <= pi (n-1)/2 .
# arg P~(e^{it}) = sum_k arg(1 - e^{it}/w_k), |w_k| >= 1  is computed from the zeros (robust, no logarithmic singularities).
import sys, time
import numpy as np
from scipy.optimize import minimize

GRID = np.exp(1j * np.linspace(0, 2 * np.pi, 180, endpoint=False))


def args(d, c):
    co = np.zeros(d[-1] + 1, complex)
    co[d] = c
    r = np.roots(co[::-1])
    a = np.abs(r)
    r = np.where(a < 1, 1 / np.conj(r), r)
    ph = r / np.abs(r)
    gap = np.abs(np.abs(r) - 1)
    off = [ph * np.exp(1j * s * np.maximum(gap, 1e-7) * f) for s in (1, -1) for f in (0.3, 1, 3, 10)]
    w = np.concatenate([GRID] + off)
    return np.angle(1 - w[:, None] / r[None, :]).sum(axis=1)


def run(n, D, seed, tmax, maxiter=250):
    rng = np.random.default_rng(seed)
    b0 = (0, None, None)
    b1 = (0, None, None)
    t0 = time.time()
    k = 0
    while time.time() - t0 < tmax:
        k += 1
        d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
        d = d // np.gcd.reduce(d[1:])
        obj = k % 2

        def f(x):
            try:
                v = args(d, x[:n] + 1j * x[n:])
            except Exception:
                return 0.0
            return -(v.max() - v.min()) / np.pi if obj else -np.abs(v).max() / np.pi
        x0 = rng.normal(size=2 * n) * np.exp(rng.normal(size=2 * n) * 0.7)
        r = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=maxiter, xatol=1e-6, fatol=1e-7))
        if obj and -r.fun > b0[0]:
            b0 = (-r.fun, d, r.x)
        if not obj and -r.fun > b1[0]:
            b1 = (-r.fun, d, r.x)
    print('n %d deg<=%d tries %d: max osc/pi %.5f (bound %d) at %s;  max |arg|/pi %.5f (bound %.1f) at %s' % (n, D, k, b0[0], n - 1, b0[1], b1[0], (n - 1) / 2, b1[1]))
    sys.stdout.flush()
    return b0, b1


if __name__ == '__main__':
    tm = float(sys.argv[1]) if len(sys.argv) > 1 else 15
    for n, D in ((3, 5), (3, 9), (3, 25), (4, 6), (4, 10), (4, 25), (5, 8), (5, 14), (6, 12)):
        run(n, D, n * 1000 + D, tm)
