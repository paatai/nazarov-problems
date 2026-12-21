"""Evidence only (claim G3): Monte Carlo for X = number of local maxima of U = log|f| - |z|^2/2 in [0,1)^2.

Critical points are the zeros of F = f' - conj(z) f; a local maximum is a zero of index -1 (det DF < 0, [P]).
For each sample the index sum of F is computed on every cell of an n x n grid of [0,1]^2 from the winding of F
along the cell boundary (corner values; valid when each edge turns by less than pi), and X is the number of
cells with winding -1.  The run is repeated on a finer grid for the first samples as a consistency check.
Expected value: E X = 1/(3 pi) = 0.1061 ([P, Theorem A3]).

Run: nice -n 10 python3 mc_x2.py
"""
import numpy as np

DEG = 50  # |z| <= sqrt(2): neglected terms are < 1e-20


def sample_counts(n, nsamp, seed, batch=200):
    rng = np.random.default_rng(seed)
    t = np.linspace(0.0, 1.0, n + 1)
    Z = t[:, None] + 1j * t[None, :]  # first index: x, second index: y
    k = np.arange(DEG + 1)
    lognorm = -0.5 * np.array([np.sum(np.log(np.arange(1, kk + 1))) for kk in k])
    zs = Z.ravel()
    # monomials z^k / sqrt(k!) and their derivatives, precomputed once
    powk = np.exp(lognorm)[:, None] * zs[None, :] ** k[:, None]
    dpow = np.zeros_like(powk)
    dpow[1:] = (k[1:] * np.exp(lognorm[1:]))[:, None] * zs[None, :] ** (k[1:] - 1)[:, None]
    out = []
    for b in range(0, nsamp, batch):
        m = min(batch, nsamp - b)
        xi = (rng.standard_normal((m, DEG + 1)) + 1j * rng.standard_normal((m, DEG + 1))) / np.sqrt(2)
        f = xi @ powk
        fp = xi @ dpow
        F = (fp - np.conj(zs)[None, :] * f).reshape(m, n + 1, n + 1)
        a = np.angle(F)

        def wrap(d):
            return (d + np.pi) % (2 * np.pi) - np.pi

        W = (wrap(a[:, 1:, :-1] - a[:, :-1, :-1]) + wrap(a[:, 1:, 1:] - a[:, 1:, :-1])
             + wrap(a[:, :-1, 1:] - a[:, 1:, 1:]) + wrap(a[:, :-1, :-1] - a[:, :-1, 1:])) / (2 * np.pi)
        W = np.rint(W).astype(int)
        out.append(np.stack([(W == -1).sum(axis=(1, 2)), (W == 1).sum(axis=(1, 2)),
                             (np.abs(W) >= 2).sum(axis=(1, 2))], axis=1))
    return np.concatenate(out)


if __name__ == "__main__":
    nsamp = 40000
    c = sample_counts(64, nsamp, seed=2026)
    X = c[:, 0]
    print(f"samples={nsamp}  grid=64x64")
    print(f"E X  ~ {X.mean():.4f} +- {X.std() / np.sqrt(nsamp):.4f}   (exact 1/(3pi) = {1 / (3 * np.pi):.4f})")
    print(f"E X^2 ~ {np.mean(X**2):.4f} +- {np.std(X**2) / np.sqrt(nsamp):.4f}")
    print(f"E #saddles ~ {c[:, 1].mean():.4f}   (exact 4/(3pi) = {4 / (3 * np.pi):.4f});  cells with |winding|>=2: {c[:, 2].sum()}")
    print("distribution of X:", {int(v): int((X == v).sum()) for v in np.unique(X)})
    c2 = sample_counts(160, 2000, seed=2026)
    print("consistency on first 2000 samples, grid 160 vs 64: X differs in",
          int((c2[:, 0] != c[:2000, 0]).sum()), "samples; saddles differ in", int((c2[:, 1] != c[:2000, 1]).sum()))
