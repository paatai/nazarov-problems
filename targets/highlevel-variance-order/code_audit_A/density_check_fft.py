"""Hostile audit A: precise check of the Morse inequality (a) for the excursion density nu_ES, d = 2 and 3.

The Bargmann-Fock field (K = exp(-|x|^2/2)) is simulated exactly as a Gaussian field on a periodic grid (circulant
embedding of the periodised covariance).  Components of {F >= l} of the piecewise linear interpolation (Freudenthal
neighbours) are counted by the position of their highest vertex in an inner cube, so there is no boundary term.  Each
realisation is counted on the grid of spacing h and on the subgrid of spacing 2h; Richardson extrapolation removes the
O(h^2) bias (maxima between grid points).  Output: nu_ES(l) - nu_ES(l') against int_l^l' (p_d - p_{d-1}) du.
In d = 2 the densities are explicit [BMM18, proof of Cor 1.19, lambda = 1, eta^2 = 2]; in d = 3 they come from H_u.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B density_check_fft.py
"""

import itertools
import math
import time

import numpy as np
from scipy import ndimage
from scipy.integrate import quad
from scipy.stats import norm


def structure(d):
    s = np.zeros((3,) * d, bool)
    for v in itertools.product((0, 1), repeat=d):
        s[tuple(1 + np.array(v))] = True
        s[tuple(1 - np.array(v))] = True
    return s


def sampler(d, n, h, rng):
    x = np.arange(n) * h
    S = n * h
    c1 = sum(np.exp(-((x + k * S) ** 2) / 2) for k in range(-2, 3))
    lam1 = np.clip(np.fft.fft(c1).real, 0, None)
    lam = lam1
    for _ in range(d - 1):
        lam = np.multiply.outer(lam, lam1)
    root = np.sqrt(lam / n**d)
    while True:
        z = rng.standard_normal((n,) * d) + 1j * rng.standard_normal((n,) * d)
        g = np.fft.fftn(root * z)
        yield g.real
        yield g.imag


def count(f, l, struct, lo, hi):
    lab, m = ndimage.label(f >= l, structure=struct)
    if m == 0:
        return 0
    mx = ndimage.maximum(f, lab, np.arange(1, m + 1))
    pos = np.nonzero(lab)
    is_top = f[pos] == mx[lab[pos] - 1]
    p = np.stack([q[is_top] for q in pos], axis=1)
    return int(np.count_nonzero(np.all((p >= lo) & (p < hi), axis=1)))


def integral_P(d, a, b, rng):
    if d == 2:
        pm = lambda x: ((x * x - 1) * norm.pdf(x) * norm.cdf(x) + x / (2 * math.pi) * math.exp(-x * x)
                        + math.exp(-0.75 * x * x) / math.sqrt(math.pi) * norm.cdf(x / math.sqrt(2))) / (2 * math.pi)
        ps = lambda x: math.exp(-0.75 * x * x) / math.sqrt(math.pi) / (2 * math.pi)
        return quad(lambda x: pm(x) - ps(x), a, b)[0]
    z = rng.standard_normal((1500000, d, d))
    lam = np.linalg.eigvalsh((z + np.transpose(z, (0, 2, 1))) / math.sqrt(2))
    us = np.linspace(a, b, 9)
    w = np.array([1, 4, 2, 4, 2, 4, 2, 4, 1]) * (us[1] - us[0]) / 3
    tot = 0.0
    for u, ww in zip(us, w):
        sh = lam - u
        det, ind = np.abs(np.prod(sh, axis=1)), np.count_nonzero(sh < 0, axis=1)
        tot += ww * (det * ((ind == d) * 1.0 - (ind == d - 1))).mean() * math.exp(-u * u / 2)
    return tot * (2 * math.pi) ** (-(d + 1) / 2)


def run(d, n, h, samples, levels, rng):
    t0 = time.time()
    st = structure(d)
    gen = sampler(d, n, h, rng)
    m = int(round(3.0 / h)) // 2 * 2
    N = np.zeros((samples, 2, len(levels)))
    sub = (slice(None, None, 2),) * d
    for s in range(samples):
        f = next(gen)
        fc = f[sub]
        for j, l in enumerate(levels):
            N[s, 0, j] = count(f, l, st, m, n - m)
            N[s, 1, j] = count(fc, l, st, m // 2, (n - m) // 2)
    vol = ((n - 2 * m) * h) ** d
    D = (N[:, :, :-1] - N[:, :, 1:]) / vol
    ext = D[:, 0] + (D[:, 0] - D[:, 1]) / 3
    out = []
    print(f"d = {d}: grid {n}^{d}, h = {h}, {samples} samples, total volume {samples * vol:.0f}, {time.time() - t0:.0f} s")
    for j in range(len(levels) - 1):
        P = integral_P(d, levels[j], levels[j + 1], rng)
        e, se = ext[:, j].mean(), ext[:, j].std(ddof=1) / math.sqrt(samples)
        out.append((e - P) / se)
        print(f"  [{levels[j]:g},{levels[j+1]:g}]: 2h {D[:, 1, j].mean():.5f}, h {D[:, 0, j].mean():.5f}, extrapolated {e:.5f} (s.e. {se:.5f});"
              f" int P_ES = {P:.5f}; difference {e - P:+.5f} = {(e - P) / se:+.1f} s.e.", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(20261224)
    run(2, 400, 0.1, 3000, np.array([1.0, 1.5, 2.0, 2.5, 3.0]), rng)
    run(3, 108, 0.15, 260, np.array([1.5, 2.0, 2.5, 3.0]), rng)
