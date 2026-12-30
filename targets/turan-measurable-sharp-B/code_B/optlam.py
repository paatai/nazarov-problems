# Curated by Paata Ivanisvili
# For a given set E (union of intervals) and point x: maximize the growth exponent (1/2)log K_{Lambda,E}(x,x) over Lambda,
# many starting points; compare with the best arithmetic progression (one-parameter family h) and with polynomials.
import sys, time
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from core import extremal, logK_poly, progression


def prec_for(lam):
    g = np.diff(np.sort(lam))
    n = len(lam)
    m = max(1e-12, g.min())
    return int(200 + 40 * n + 2.2 * n * max(0.0, np.log2(1.0 / m)) * 1.0)


def safe(lam, ivs, x, grad=True):
    p = prec_for(lam)
    for _ in range(4):
        o = extremal(lam, ivs, x, p, grad)
        if np.isfinite(o['logK']) and float(o['K'].rad()) < 1e-6 * abs(float(o['K'].mid())):
            return o
        p *= 2
    return o


GMIN = np.log(0.03)
GMAX = np.log(60.0)


def fun(z, ivs, x):
    g = np.exp(z)
    lam = np.concatenate([[0.0], np.cumsum(g)])
    o = safe(lam, ivs, x)
    gl = o['grad']
    # d/dgap_j = sum_{k>j} d/dlam_k
    tail = np.cumsum(gl[::-1])[::-1]
    return -o['logK'], -(tail[1:] * g)


def optimize(lam0, ivs, x, maxiter=150):
    g = np.diff(np.sort(lam0))
    z0 = np.clip(np.log(np.maximum(g, 1e-9)), GMIN, GMAX)
    r = minimize(fun, z0, args=(ivs, x), jac=True, method='L-BFGS-B', bounds=[(GMIN, GMAX)] * len(z0), options=dict(maxiter=maxiter, ftol=1e-10, gtol=1e-7))
    lam = np.concatenate([[0.0], np.cumsum(np.exp(r.x))])
    return -r.fun, lam, r.nit


def best_progression(n, ivs, x, hmin, hmax, m=160):
    hs = np.exp(np.linspace(np.log(hmin), np.log(hmax), m))
    v = np.array([safe(progression(n, h), ivs, x, False)['logK'] for h in hs])
    i = int(np.argmax(v))
    lo, hi = hs[max(0, i - 1)], hs[min(m - 1, i + 1)]
    r = minimize_scalar(lambda h: -safe(progression(n, h), ivs, x, False)['logK'], bounds=(lo, hi), method='bounded', options=dict(xatol=1e-7))
    return -r.fun, r.x


def starts(n, T, rng, tries):
    out = []
    for t in range(tries):
        kind = t % 5
        if kind == 0:
            kap = np.exp(rng.uniform(np.log(1.0), np.log(40.0)))
            out.append(('unif%.1f' % kap, np.sort(rng.uniform(0, kap * n / T, n))))
        elif kind == 1:
            h = np.exp(rng.uniform(np.log(T / 5), np.log(6 * T)))
            lam = 2 * np.pi * np.arange(n) / h
            out.append(('prog%.2f' % h, np.sort(lam + rng.normal(size=n) * 0.15 * 2 * np.pi / h)))
        elif kind == 2:
            k = rng.integers(2, 6)
            c = np.sort(rng.uniform(0, 6 * n / T, k))
            out.append(('clus%d' % k, np.sort(c[rng.integers(0, k, n)] + rng.normal(size=n) * 0.5 / T)))
        elif kind == 3:
            # progression with multiplicity 2 or 3
            m = rng.integers(2, 4)
            h = np.exp(rng.uniform(np.log(T / 5), np.log(2 * T)))
            lam = 2 * np.pi * (np.arange(n) // m) / h + (np.arange(n) % m) * 0.3 / T
            out.append(('mult%d,%.2f' % (m, h), np.sort(lam)))
        else:
            # two blocks with different steps
            h1, h2 = np.exp(rng.uniform(np.log(T / 5), np.log(4 * T), 2))
            k = rng.integers(2, n - 1)
            a = 2 * np.pi * np.arange(k) / h1
            b = a[-1] + 2 * np.pi * np.arange(1, n - k + 1) / h2
            out.append(('2blk', np.concatenate([a, b])))
    return out


def study(name, n, ivs, x, tries, seed, T=None):
    rng = np.random.default_rng(seed)
    pts = [x] + [e for iv in ivs for e in iv]
    T = T or (max(pts) - min(pts))
    t0 = time.time()
    lp = logK_poly(n, ivs, x, 200 + 60 * n)
    bp, h = best_progression(n, ivs, x, T / 6, 20 * T)
    res = []
    for kind, lam0 in starts(n, T, rng, tries):
        v, lam, it = optimize(lam0, ivs, x)
        res.append((v, kind, lam, it))
    res.sort(key=lambda r: -r[0])
    c = 1.0 / (2 * (n - 1))
    print('== %s n=%d E=%s x=%.3f T=%.3f  poly %.4f  prog %.4f (h=%.4f)  target log(4T/|E|)=%.4f' % (name, n, [tuple(np.round(i, 3)) for i in ivs], x, T, lp * c, bp * c, h, np.log(4 * T / sum(b - a for a, b in ivs))))
    for v, kind, lam, it in res[:6]:
        g = np.diff(lam) * h / (2 * np.pi)
        print('   opt %.4f  (minus prog %.2e) from %s it %d  gaps*h/2pi: %s' % (v * c, (v - bp) * c, kind, it, np.round(g, 2)))
    print('   all values:', np.round([r[0] * c for r in res], 4), ' time %.1f' % (time.time() - t0))
    sys.stdout.flush()
    return res, (lp, bp, h)


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    tries = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    # two equal intervals, x in the middle
    study('equal, middle', n, [(-1.5, -1.0), (1.0, 1.5)], 0.0, tries, 1)
    # x at the far left, two equal intervals to the right
    study('equal, one-sided', n, [(1.0, 1.5), (3.0, 3.5)], 0.0, tries, 2)
    # unequal intervals
    study('unequal, middle', n, [(-1.6, -1.0), (0.7, 1.0)], 0.0, tries, 3)
    study('unequal2, middle', n, [(-1.5, -1.0), (2.0, 2.2)], 0.0, tries, 4)
