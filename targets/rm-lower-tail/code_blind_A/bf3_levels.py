"""Evidence for T2 (nu(l) > 0 at every level, nu(l) = nu(-l)) for the Bargmann-Fock field in R^3.

F = q*W with q(x) = (2/pi)^{3/4} e^{-|x|^2}, sampled on a periodic grid of spacing h by FFT convolution of
discretised white noise. For generic F, the components of {F = l} contained in a box are in bijection with the
nodal domains of F - l (components of {F > l} or {F < l}) whose closure lies in the box: each such component is
the outer boundary of exactly one of them (the nodal domain on its inner side, as in Lemma 4.1(c)-(d)). We count
grid clusters of {F > l} and {F < l} that do not touch the faces of the box, with the dual connectivities
(26 for one phase, 6 for the other) and report both choices; their gap indicates the discretisation error.
"""
import sys

import numpy as np
from scipy import ndimage

STRUCT6 = ndimage.generate_binary_structure(3, 1)
STRUCT26 = ndimage.generate_binary_structure(3, 3)


def bf_field(n, h, rng):
    x = np.fft.fftfreq(n, d=1.0 / n) * h
    r2 = x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None, :] ** 2
    q = (2 / np.pi) ** 0.75 * np.exp(-r2)
    w = rng.standard_normal((n, n, n)) * h ** 1.5
    return np.fft.irfftn(np.fft.rfftn(w) * np.fft.rfftn(q), s=(n, n, n), axes=(0, 1, 2))


def interior_clusters(mask, struct):
    lab, k = ndimage.label(mask, structure=struct)
    if k == 0:
        return 0
    faces = np.concatenate([lab[0].ravel(), lab[-1].ravel(), lab[:, 0].ravel(), lab[:, -1].ravel(),
                            lab[:, :, 0].ravel(), lab[:, :, -1].ravel()])
    touching = np.unique(faces[faces > 0])
    return k - touching.size


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 144
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    h = 0.25
    side = n * h
    levels = [-2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0]
    rng = np.random.default_rng(20261221)
    a = np.zeros((samples, len(levels)))
    b = np.zeros((samples, len(levels)))
    var = []
    for s in range(samples):
        f = bf_field(n, h, rng)
        var.append(f.var())
        for j, l in enumerate(levels):
            up, lo = f > l, f < l
            a[s, j] = interior_clusters(up, STRUCT26) + interior_clusters(lo, STRUCT6)
            b[s, j] = interior_clusters(up, STRUCT6) + interior_clusters(lo, STRUCT26)
    vol = side ** 3
    print(f"m=3 Bargmann-Fock, grid n={n}, h={h}, box side {side}, samples={samples}, "
          f"mean sample variance {np.mean(var):.4f}")
    print("level   count/vol (26 up, 6 down)   count/vol (6 up, 26 down)   average   rel. sd across samples")
    for j, l in enumerate(levels):
        ma, mb = a[:, j].mean() / vol, b[:, j].mean() / vol
        avg = (a[:, j] + b[:, j]) / 2
        rsd = avg.std(ddof=1) / avg.mean() if avg.mean() > 0 else float("nan")
        print(f"{l:+5.2f}   {ma:.5f}                     {mb:.5f}                     "
              f"{(ma + mb) / 2:.5f}   {rsd:.3f}")


if __name__ == "__main__":
    main()
