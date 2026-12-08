"""Numerical checks of the cut lemma (constructor_B.md, Lemma 2.1) and of its failure for s >= 2.

For a discrete measure nu = sum w_i delta_{x_i} and centre p = 0, the radial cut energy
    Y(t) = sum_{i,j : r_i <= t < r_j} w_i w_j |x_i - x_j|^{-s}
is piecewise constant in t; it is computed exactly with a difference array over the sorted radii.
We report the median of Y over t in [T1, T2], normalised by m^2 L^{-s}. Lemma 2.1 says that for
s < 2 this median is <= A_s for EVERY finite measure. Evidence only.
"""
import numpy as np

rng = np.random.default_rng(12345)
D = 3
T1, T2 = 2.0, 4.0
L = T2 - T1


def cut_energy_median(X, w, s, t_lo=T1, t_hi=T2):
    r = np.linalg.norm(X, axis=1)
    order = np.argsort(r)
    X, w, r = X[order], w[order], r[order]
    n = len(r)
    events_t = []
    events_v = []
    for i in range(n - 1):
        dif = X[i + 1:] - X[i]
        dist = np.linalg.norm(dif, axis=1)
        val = w[i] * w[i + 1:] * np.where(dist > 0, dist, np.inf) ** (-s)
        # pair (i, j>i) with r_i <= r_j contributes on [r_i, r_j)
        events_t.append(np.full(n - 1 - i, r[i]))
        events_v.append(val)
        events_t.append(r[i + 1:])
        events_v.append(-val)
    if not events_t:
        return 0.0
    et = np.concatenate(events_t)
    ev = np.concatenate(events_v)
    o = np.argsort(et, kind="stable")
    et, ev = et[o], ev[o]
    cum = np.cumsum(ev)
    # Y(t) = cum at last event <= t ; restrict to [t_lo, t_hi]
    knots = np.concatenate([[t_lo], et[(et > t_lo) & (et < t_hi)], [t_hi]])
    vals = []
    lens = []
    for a, b in zip(knots[:-1], knots[1:]):
        if b <= a:
            continue
        k = np.searchsorted(et, a, side="right") - 1
        vals.append(cum[k] if k >= 0 else 0.0)
        lens.append(b - a)
    vals = np.array(vals)
    lens = np.array(lens)
    o = np.argsort(vals)
    vals, lens = vals[o], lens[o]
    c = np.cumsum(lens)
    k = np.searchsorted(c, (t_hi - t_lo) / 2.0)
    return vals[min(k, len(vals) - 1)]


def unit(v):
    return v / np.linalg.norm(v)


def radial_chain(N, m=1.0):
    e = unit(rng.normal(size=D))
    rad = T1 + (np.arange(N) + 0.5) * L / N
    return rad[:, None] * e[None, :], np.full(N, m / N)


def blobs(nb, pts_per_blob, blob_radius, m=1.0, radii=None):
    if radii is None:
        radii = rng.uniform(T1, T2, size=nb)
    X = []
    for rr in radii:
        c = rr * unit(rng.normal(size=D))
        P = rng.normal(size=(pts_per_blob, D))
        P = P / np.linalg.norm(P, axis=1)[:, None] * blob_radius * rng.uniform(0, 1, size=(pts_per_blob, 1)) ** (1 / D)
        X.append(c + P)
    X = np.vstack(X)
    return X, np.full(len(X), m / len(X))


def tube(levels, branching=2, m=1.0):
    """Self-similar radial chain (thin radial tube): 2^levels atoms on a slightly jittered radial
    segment, jitter at the finest scale only (a discretised 1-dimensional radial segment)."""
    N = branching ** levels
    e = unit(rng.normal(size=D))
    rad = T1 + (np.arange(N) + 0.5) * L / N
    jitter = rng.normal(size=(N, D)) * (0.1 * L / N)
    return rad[:, None] * e[None, :] + jitter, np.full(N, m / N)


def uniform_annulus(n, m=1.0, rmax=6.0):
    X = rng.normal(size=(n, D))
    X = X / np.linalg.norm(X, axis=1)[:, None]
    rr = rng.uniform(1.0, rmax, size=(n, 1))
    return X * rr, np.full(n, m / n)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from constants import A_s

    print("median of Y over [T1,T2] / (m^2 L^-s)")
    for s in [1.2, 1.5, 1.8]:
        print(f"--- s = {s}  (A_s = {A_s(s):.3e})")
        cases = {
            "uniform annulus n=1500": uniform_annulus(1500),
            "radial chain N=2": radial_chain(2),
            "radial chain N=64": radial_chain(64),
            "radial chain N=1024": radial_chain(1024),
            "1 dense blob": blobs(1, 800, 0.01),
            "20 dense blobs": blobs(20, 60, 0.01),
            "200 tiny blobs": blobs(200, 8, 0.002),
            "covering chain of blobs": blobs(100, 10, 0.01, radii=T1 + (np.arange(100) + 0.5) * L / 100),
            "tube 2^10": tube(10),
        }
        for name, (X, w) in cases.items():
            mmass = w.sum()
            med = cut_energy_median(X, w, s)
            print(f"   {name:28s} {med / (mmass ** 2 * L ** (-s)):10.4f}")
    print("--- failure for s >= 2: radial chains and tubes at fixed mass")
    for s in [2.0, 2.5]:
        for N in [16, 64, 256, 1024]:
            X, w = radial_chain(N)
            med = cut_energy_median(X, w, s)
            print(f"   s={s} chain N={N:5d}: median/(m^2 L^-s) = {med / (L ** (-s)):10.3f}"
                  f"   (N^(s-2) = {N ** (s - 2):8.3f})")
    for lev in [4, 6, 8, 10]:
        X, w = tube(lev)
        med = cut_energy_median(X, w, 2.0)
        print(f"   s=2 tube 2^{lev:2d} atoms: median/(m^2 L^-2) = {med / (L ** (-2.0)):8.3f}")
