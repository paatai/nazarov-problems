# Curated by Paata Ivanisvili
# Numerical experiment (evidence only): C_nu(r) for nu = mu * S_lam mu' at several scales.
# mu, mu' are replaced by the atomic measures obtained by stopping the words at contraction <= delta
# (position f_w(0), weight p_w), rounded to a grid of step delta; convolution by FFT.
import numpy as np, sys, math
from scipy.fft import rfft, irfft

def atoms(maps, delta):
    """maps: list of (lambda, t, p). returns positions, weights of the stopped words"""
    pos = [np.array([0.0])]; lam = np.array([1.0]); x = np.array([0.0]); w = np.array([1.0])
    X, W = [], []
    while x.size:
        nx = np.concatenate([x + lam * t for l, t, p in maps])
        nl = np.concatenate([lam * l for l, t, p in maps])
        nw = np.concatenate([w * p for l, t, p in maps])
        done = nl <= delta
        X.append(nx[done]); W.append(nw[done])
        x, lam, w = nx[~done], nl[~done], nw[~done]
    return np.concatenate(X), np.concatenate(W)

def C(maps1, maps2, lamb, delta, radii):
    X, W = atoms(maps1, delta); Y, V = atoms(maps2, delta / max(1, abs(lamb)))
    Y = Y * lamb
    n = int((X.max() + Y.max()) / delta) + 4
    size = 1 << int(math.ceil(math.log2(n + 4)))
    a = np.bincount(np.rint(X / delta).astype(np.int64), weights=W, minlength=size)
    b = np.bincount(np.rint(Y / delta).astype(np.int64), weights=V, minlength=size)
    m = irfft(rfft(a, workers=2) * rfft(b, workers=2), n=size, workers=2)
    m[m < 1e-18] = 0; m /= m.sum()
    cum = np.concatenate([[0.0], np.cumsum(m)])
    out = []
    idx = np.arange(size)
    for r in radii:
        k = int(round(r / delta))
        hi = np.minimum(idx + k + 1, size); lo = np.maximum(idx - k, 0)
        out.append(float(np.dot(m, cum[hi] - cum[lo])))
    return X.size, Y.size, size, out

def table(name, maps1, maps2, base, nmin, nmax, delta, lambdas, bound, expected):
    print(f"--- {name}: proved upper bound for D_+ at lambda=1: {bound:.5f}; min(D+D',1) = {expected:.5f}")
    radii = [base ** (-n) for n in range(nmin, nmax + 1)]
    for lamb in lambdas:
        n1, n2, size, c = C(maps1, maps2, lamb, delta, radii)
        loc = [math.log(c[i] / c[i + 1]) / math.log(radii[i] / radii[i + 1]) for i in range(len(c) - 1)]
        half = len(c) // 2
        slope = np.polyfit(np.log(radii[half - 2:]), np.log(c[half - 2:]), 1)[0]
        print(f" lambda={lamb:.6f} atoms {n1},{n2} grid {size}: local slopes " + " ".join(f"{s:.3f}" for s in loc) + f" | fitted (finer half) {slope:.4f}")

if __name__ == "__main__":
    eps = 1 / 20
    m1 = [(1/3, 0, (1-eps)/2), (1/3, 2/3, (1-eps)/2), (1/4, 3/8, eps)]
    m2 = [(1/3, 0, .5), (1/3, 2/3, .5)]
    d = 3.0 ** (-12.0)
    table("Theorem 1", m1, m2, 3.0, 1, 10, d, [1.0, 1/3, 1/4, 3/4, 0.5, math.sqrt(2)/2, 0.8137, math.pi/4], 0.986168, 1.0)
    from scipy.optimize import brentq
    s = brentq(lambda t: 16.0 ** (-t) + 36.0 ** (-t) - 1, .1, .5)
    M1 = [(1/16, 0, .5*16**-s), (1/16, .5, .5*16**-s), (1/36, .25, .5*36**-s), (1/36, .75, .5*36**-s)]
    M2 = [(1/24, 0, .5), (1/24, .5, .5)]
    d = 24.0 ** (-4.4)
    table("Theorem 3", M1, M2, math.sqrt(24.0), 1, 8, d, [1.0, 2/3, 3/2, 0.7613, math.sqrt(2)/2, 0.8911, math.pi/4], 0.638268, 0.656799)
