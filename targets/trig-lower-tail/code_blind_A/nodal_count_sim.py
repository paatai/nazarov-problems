"""Evidence only (blind reconstruction A, target trig-lower-tail): Monte Carlo for the number of
nodal components N(f_L) of the trigonometric ensemble on T^2 = R^2 / 2 pi Z^2, cube and ball cutoffs.

f_L = Re(sum_{k in Lambda_L} z_k e^{i k.x}), z_k i.i.d. complex N(0, 2/D): same law as the ensemble of the brief.
The field is synthesized on an n x n grid by an inverse FFT (n > 2L+1, so there is no aliasing).
Nodal domains are labelled with 4-connectivity for {f > 0} and 8-connectivity for {f <= 0} (a consistent digital
topology pair), with periodic identifications. On the torus, N = (#domains) - 1 + [some component is
non-contractible], so N_est = #domains - 1 is off by at most 1.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 nodal_count_sim.py > results.txt   (about 20 s, 1 core)
"""
import sys
import time

import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

S4 = ndimage.generate_binary_structure(2, 1)
S8 = ndimage.generate_binary_structure(2, 2)


def frequencies(L, cutoff):
    r = int(np.floor(L))
    k1, k2 = np.meshgrid(np.arange(-r, r + 1), np.arange(-r, r + 1), indexing="ij")
    k1, k2 = k1.ravel(), k2.ravel()
    if cutoff == "ball":
        keep = k1 * k1 + k2 * k2 <= L * L
        k1, k2 = k1[keep], k2[keep]
    return k1, k2


def sample_coeffs(rng, D):
    return (rng.standard_normal(D) + 1j * rng.standard_normal(D)) / np.sqrt(D)


def field_on_grid(k1, k2, z, n):
    A = np.zeros((n, n), dtype=complex)
    np.add.at(A, (k1 % n, k2 % n), z)
    return np.real(np.fft.ifft2(A) * (n * n))


def periodic_components(mask, structure, diagonal):
    lab, nl = ndimage.label(mask, structure=structure)
    if nl == 0:
        return 0
    n = mask.shape[0]
    pairs = []

    def link(a, b):
        ok = (a > 0) & (b > 0)
        if ok.any():
            pairs.append(np.stack([a[ok], b[ok]]))

    link(lab[:, 0], lab[:, -1])
    link(lab[0, :], lab[-1, :])
    if diagonal:
        idx = np.arange(n)
        for s in (1, -1):
            link(lab[idx, 0], lab[(idx + s) % n, -1])
            link(lab[0, idx], lab[-1, (idx + s) % n])
    if not pairs:
        return nl
    p = np.concatenate(pairs, axis=1) - 1
    g = coo_matrix((np.ones(p.shape[1]), (p[0], p[1])), shape=(nl, nl))
    return connected_components(g, directed=False)[0]


def nodal_estimate(f):
    pos = f > 0
    return periodic_components(pos, S4, False) + periodic_components(~pos, S8, True) - 1


def main():
    rng = np.random.default_rng(20261221)
    out = sys.stdout
    t0 = time.time()

    out.write("# resolution check: same fields on grids 16L and 32L; |N_16L - N_32L| in components\n")
    for cutoff in ("cube", "ball"):
        for L in (8.0, 16.0):
            k1, k2 = frequencies(L, cutoff)
            d, ref = [], []
            for _ in range(40):
                z = sample_coeffs(rng, k1.size)
                a = nodal_estimate(field_on_grid(k1, k2, z, 16 * int(L)))
                b = nodal_estimate(field_on_grid(k1, k2, z, 32 * int(L)))
                d.append(abs(a - b))
                ref.append(b)
            out.write(f"{cutoff} L={L:.0f}: mean |diff| {np.mean(d):.2f}, max {np.max(d)}, mean N {np.mean(ref):.1f}\n")

    out.write("\n# cutoff  L  D  samples  mean(N/V_L)  sd(N/V_L)  sd*sqrt(V_L)  q01  q05  min  frac{N/V_L < 0.8*mean}\n")
    for cutoff in ("cube", "ball"):
        for L in (4.0, 8.0, 12.0, 16.0, 24.0, 32.0):
            k1, k2 = frequencies(L, cutoff)
            D = k1.size
            n = 16 * int(np.ceil(L))
            V = (2 * np.pi * L) ** 2
            ns = 1000 if L <= 16 else 400
            x = np.array([nodal_estimate(field_on_grid(k1, k2, sample_coeffs(rng, D), n)) for _ in range(ns)]) / V
            m, s = x.mean(), x.std(ddof=1)
            out.write(
                f"{cutoff:4s} {L:4.0f} {D:5d} {ns:4d}  {m:.5f}  {s:.5f}  {s * np.sqrt(V):.4f}  "
                f"{np.quantile(x, 0.01):.5f}  {np.quantile(x, 0.05):.5f}  {x.min():.5f}  {np.mean(x < 0.8 * m):.4f}\n"
            )
            out.flush()
    out.write(f"\n# elapsed {time.time() - t0:.1f} s\n")


if __name__ == "__main__":
    main()
