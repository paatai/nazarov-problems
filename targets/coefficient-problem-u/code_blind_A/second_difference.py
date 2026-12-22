"""Elementary inequality (7.1): for complex x != 0, y, e
    | |x+y+e| - |x+y| - |x+e| + |x| |  <=  8 |y| |e| / |x| .
Random search and a local search for the largest value of |second difference| * |x| / (|y||e|).
Evidence only (the inequality is proved in the report).
"""
import numpy as np

rng = np.random.default_rng(7)


def ratio(x, y, e):
    d = np.abs(np.abs(x + y + e) - np.abs(x + y) - np.abs(x + e) + np.abs(x))
    return d * np.abs(x) / (np.abs(y) * np.abs(e))


for real in (True, False):
    n = 2_000_000
    rad = lambda: 10 ** rng.uniform(-3, 3, size=n)
    arg = (lambda: np.pi * rng.integers(0, 2, size=n)) if real else (lambda: 2 * np.pi * rng.uniform(size=n))
    x, y, e = np.ones(n), rad() * np.exp(1j * arg()), rad() * np.exp(1j * arg())
    r = ratio(x, y, e)
    i = np.argsort(r)[-50:]
    best = r[i].max()
    y, e = y[i], e[i]
    for step in np.geomspace(.3, 1e-6, 400):      # local improvement
        p = 1 + step * rng.standard_normal((200, 50))
        t = 0 if real else step * rng.standard_normal((200, 50))
        s = 0 if real else step * rng.standard_normal((200, 50))
        yy, ee = y * p * np.exp(1j * t), e * (1 + step * rng.standard_normal((200, 50))) * np.exp(1j * s)
        rr = ratio(1.0, yy, ee)
        k = rr.argmax(axis=0)
        better = rr[k, range(50)] > ratio(1.0, y, e)
        y = np.where(better, yy[k, range(50)], y)
        e = np.where(better, ee[k, range(50)], e)
        best = max(best, ratio(1.0, y, e).max())
    print('%s case: largest value found %.4f (claimed bound 8)' % ('real' if real else 'complex', best))
