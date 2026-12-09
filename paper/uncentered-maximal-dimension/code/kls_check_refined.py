"""Hostile audit: refined local KLS ratio at t = 0.8 (squares clipped to stay inside [0,1]^2; points of E get M = 1 exactly).
Output: kls_check_refined.txt (stdout)."""
import numpy as np
from kls_check import dens


def local_measure(t, h, ns, nf):
    xs = np.arange(h / 2, 1, h)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    X = X.ravel(); Y = Y.ravel()
    best = np.zeros_like(X)
    for s in np.linspace(0.3, 1.0, ns):
        for al in np.linspace(0, 1, nf):
            a = np.clip(X - al * s, 0, 1 - s)
            for be in np.linspace(0, 1, nf):
                b = np.clip(Y - be * s, 0, 1 - s)
                ok = (X >= a - 1e-12) & (X <= a + s + 1e-12) & (Y >= b - 1e-12) & (Y <= b + s + 1e-12)
                best = np.maximum(best, np.where(ok, dens(a, b, s), 0))
    best[~((X > 0.5) & (Y > 0.5))] = 1.0
    return (best > t).sum() * h * h


if __name__ == "__main__":
    for (h, ns, nf) in [(1 / 64, 60, 21), (1 / 128, 100, 33)]:
        m = local_measure(0.8, h, ns, nf)
        print({"t": 0.8, "h": h, "n_sides": ns, "n_pos": nf, "local_ratio_lb": round(0.8 * m / 0.75, 4)}, flush=True)
