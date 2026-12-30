# Curated by Paata Ivanisvili
# Joint maximization of K_{Lambda,E}(0,0) over E subset [0,1], |E| = delta (E -> sublevel set of the extremal function)
# and over Lambda (gradient steps).  One-sided problem, x = 0, T = 1.  Compares with the polynomial value
#   K_pol = delta^{-1} sum_{k<n} (2k+1) P_k(2/delta-1)^2 .
import sys, time
import numpy as np
from flint import arb, ctx
from core import extremal, u_values
from optlam import safe


def kpol(n, delta):
    ctx.prec = 400
    x = arb(2) / arb(float(delta)) - 1
    p = [arb(1), x]
    for k in range(1, n):
        p.append(((2 * k + 1) * x * p[k] - k * p[k - 1]) / (k + 1))
    return float((sum((2 * k + 1) * q * q for k, q in enumerate(p[:n])) / arb(float(delta))).mid().log())


def sublevel(out, delta, m=800):
    ts = (np.arange(m) + 0.5) / m
    u = u_values(out, ts)
    k = int(round(delta * m))
    idx = np.argsort(u)[:k]
    mask = np.zeros(m, bool)
    mask[idx] = True
    ivs = []
    i = 0
    while i < m:
        if mask[i]:
            j = i
            while j < m and mask[j]:
                j += 1
            ivs.append((i / m, j / m))
            i = j
        else:
            i += 1
    return ivs


def ascend_E(lam, ivs, delta, maxit=30, tol=1e-6):
    o = safe(np.array(lam), ivs, 0.0, False)
    v = o['logK']
    for it in range(maxit):
        iv2 = sublevel(o, delta)
        o2 = safe(np.array(lam), iv2, 0.0, False)
        if not (o2['logK'] > v + tol):
            break
        v, ivs, o = o2['logK'], iv2, o2
    return v, ivs


def ascend(lam, ivs, delta, steps=60, gmin=0.02):
    """alternate E-steps and gradient steps in log-gaps"""
    v, ivs = ascend_E(lam, ivs, delta)
    lam = np.sort(np.array(lam, float))
    st = 0.3
    for s in range(steps):
        o = safe(lam, ivs, 0.0, True)
        g = np.diff(lam)
        gl = o['grad']
        tail = np.cumsum(gl[::-1])[::-1][1:] * g
        nrm = np.abs(tail).max() + 1e-300
        ok = False
        for _ in range(8):
            z = np.log(g) + st * tail / nrm
            z = np.maximum(z, np.log(gmin))
            l2 = np.concatenate([[0.0], np.cumsum(np.exp(z))])
            v2 = safe(l2, ivs, 0.0, False)['logK']
            if v2 > v + 1e-9:
                ok = True
                break
            st *= 0.4
        if not ok:
            v3, iv3 = ascend_E(lam, ivs, delta)
            if v3 <= v + 1e-6:
                break
            v, ivs = v3, iv3
            st = 0.1
            continue
        lam = l2
        v = v2
        st = min(1.0, st * 1.6)
        if s % 3 == 2:
            v, ivs = ascend_E(lam, ivs, delta, maxit=4)
    v, ivs = ascend_E(lam, ivs, delta)
    return v, lam, ivs


def random_E(delta, rng):
    k = rng.integers(1, 5)
    w = rng.dirichlet(np.ones(k)) * delta
    g = rng.dirichlet(np.ones(k + 1)) * (1 - delta)
    ivs = []
    x = 0.0
    for i in range(k):
        x += g[i]
        ivs.append((x, x + w[i]))
        x += w[i]
    return ivs


if __name__ == '__main__':
    n = int(sys.argv[1]); delta = float(sys.argv[2]); tries = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    rng = np.random.default_rng(seed)
    base = kpol(n, delta)
    c = 1.0 / (2 * (n - 1))
    print('n', n, 'delta', delta, 'poly: growth/degree %.4f  Q=%.4f' % (base * c, np.exp(base * c) * delta))
    sys.stdout.flush()
    for t in range(tries):
        kind = t % 3
        h = np.exp(rng.uniform(np.log(0.2), np.log(1.6)))
        if kind == 0:
            lam = 2 * np.pi * np.arange(n) / h
        elif kind == 1:
            lam = np.sort(rng.uniform(0, np.exp(rng.uniform(0, 3.5)) * n, n))
            h = 0
        else:
            lam = np.sort(2 * np.pi * np.arange(n) / h + rng.normal(size=n) * 0.4 / h)
        t0 = time.time()
        v, l, ivs = ascend(lam, random_E(delta, rng), delta)
        print('  try %d kind %d h %.3f -> value/degree %.4f (poly %.4f) Q=%.4f  spread/n %.2f  E: %s  time %.1f' % (t, kind, h, v * c, base * c, np.exp(v * c) * delta, l[-1] / n, ' '.join('[%.3f,%.3f]' % i for i in ivs[:8]), time.time() - t0))
        print('      gaps', np.round(np.diff(l), 2))
        sys.stdout.flush()
