"""Fits of the polynomial minima delta_n(eps) (running minimum over degrees, since delta_n is non-increasing).
Models over n >= 8:  (P) d_inf + a n^-p,  (L) d_inf + a / log n,  (P0) a n^-p,  (L0) a (log n)^-q.
The point is only to show which models are compatible with the data; none of this is evidence of the limit's value.
Usage: python3 extrap.py FILE.json [FILE2.json ...]  (entries merged by degree)
"""
import sys
import json
import numpy as np
from scipy.optimize import curve_fit


def load(files):
    d = {}
    for fn in files:
        for k, v in json.load(open(fn))["delta_n_upper"].items():
            d[int(k)] = min(v, d.get(int(k), 1.0))
    n = np.array(sorted(d))
    y = np.minimum.accumulate(np.array([d[k] for k in n]))
    return n, y


def main():
    n, y = load(sys.argv[1:])
    m = n >= 8
    n, y = n[m].astype(float), y[m]
    models = {
        "P  d+a n^-p": (lambda x, d, a, p: d + a * x ** -p, [0.03, 0.3, 0.5]),
        "L  d+a/log n": (lambda x, d, a: d + a / np.log(x), [0.03, 0.2]),
        "P0 a n^-p": (lambda x, a, p: a * x ** -p, [0.3, 0.3]),
        "L0 a/log(n)^q": (lambda x, a, q: a * np.log(x) ** -q, [0.3, 1.0]),
    }
    print(f"degrees {int(n[0])}..{int(n[-1])} ({len(n)} points); last value {y[-1]:.5f}")
    for name, (f, p0) in models.items():
        try:
            p, _ = curve_fit(f, n, y, p0=p0, maxfev=20000)
            res = y - f(n, *p)
            pred = f(np.array([1e3, 1e4, 1e6]), *p)
            print(f"  {name:15s} params {np.round(p, 4)}  rms resid {np.sqrt(np.mean(res ** 2)):.2e}  "
                  f"max |resid| {np.max(np.abs(res)):.2e}  predicted n=1e3,1e4,1e6: {np.round(pred, 4)}")
        except Exception as e:
            print(f"  {name:15s} failed: {e}")


if __name__ == "__main__":
    main()
