"""Experiment 2: g(z) = z exp(alpha z + beta z^2/2), |beta|<1 (so U -> -inf at infinity).

Sinks: the zero 0 and 'infinity'.  Critical points solve 1 + alpha z + beta z^2 = |z|^2
(two real conics, <= 4 solutions).  Index: #max = #saddles.
Scan alpha >= 0 (rotation normalisation), beta in the upper half disc; for each configuration
with 2 saddles, trace the 4 descending separatrices and record whether some saddle has
BOTH descending separatrices ending at the zero 0 (loop saddle).
"""
import numpy as np
import itertools
from flow import Landscape


def crit_points(alpha, beta):
    a1, a2 = alpha.real, alpha.imag
    b1, b2 = beta.real, beta.imag
    # Real: 1 + a1 x - a2 y + b1 (x^2-y^2) - 2 b2 x y - x^2 - y^2 = 0
    # Imag: a1 y + a2 x + b2 (x^2-y^2) + 2 b1 x y = 0
    # Solve numerically by Newton from a grid of starts.
    L = lambda z: 1 / z + alpha + beta * z
    dL = lambda z: -1 / z ** 2 + beta
    ls = Landscape(L, dL, zeros=[0j])
    pts = []
    for x0 in np.linspace(-6, 6, 13):
        for y0 in np.linspace(-6, 6, 13):
            z0 = x0 + 1j * y0
            if abs(z0) < 1e-3:
                continue
            try:
                z = ls.newton(z0, maxit=60)
            except ZeroDivisionError:
                continue
            if not np.isfinite(z) or abs(z) > 50 or abs(z) < 1e-8:
                continue
            if abs(L(z) - np.conj(z)) > 1e-10:
                continue
            if all(abs(z - p) > 1e-7 for p in pts):
                pts.append(z)
    return ls, pts


def analyse(alpha, beta, rmax=40.0):
    ls, pts = crit_points(alpha, beta)
    res = dict(alpha=alpha, beta=beta, pts=pts, saddles=[], maxima=[])
    for p in pts:
        c = ls.classify(p)
        if c['kind'] == 'saddle':
            res['saddles'].append(p)
        else:
            res['maxima'].append(p)
    ends = []
    for s in res['saddles']:
        c = ls.classify(s)
        e = []
        for sgn in (+1, -1):
            path, st, info = ls.trace(s + 1e-6 * sgn * c['h_desc'], direction=-1,
                                      rmax=rmax, crit=[p for p in pts if p != s],
                                      tmax=300)
            e.append(st)
        ends.append(e)
    res['ends'] = ends
    res['loop0'] = any(e == ['zero', 'zero'] for e in ends)
    res['loopinf'] = any(e == ['far', 'far'] for e in ends)
    return res


if __name__ == '__main__':
    found = []
    count = 0
    for alpha in np.linspace(0.0, 3.0, 16):
        for rb in np.linspace(0.05, 0.95, 10):
            for th in np.linspace(0, np.pi, 13):
                beta = rb * np.exp(1j * th)
                res = analyse(alpha, beta)
                if len(res['saddles']) >= 2:
                    count += 1
                    tag = ''
                    if res['loop0']:
                        tag += ' LOOP@0'
                        found.append((alpha, beta))
                    if res['loopinf']:
                        tag += ' LOOP@inf'
                    if tag:
                        print(f"alpha={alpha:.3f} beta={beta:.3f} #max={len(res['maxima'])} #sad={len(res['saddles'])} ends={res['ends']}{tag}", flush=True)
    print('configurations with >=2 saddles:', count)
    print('loop at 0 found:', len(found))
