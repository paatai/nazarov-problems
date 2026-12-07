"""Dirty-corner families for (Q*_2) (constructor_B.md, sections 6 and 8), evidence only.

R = Q_N union X, with X inside [-N/2, 3N/2)^2 minus Q_N and local density theta(k) = (1 - d(k)/(N/2))_+, d = Euclidean distance to Q_N.
  'sturm' : X = {k : frac(k.alpha) < theta(k)}, alpha = (sqrt2 - 1, sqrt3 - 1)   (deterministic dithering)
  'random': X = {k : U_k < theta(k)}, U_k iid uniform (seed 1)                     (random dithering)
  'square': X empty
  'sturm_inf': as 'sturm' with d = sup-norm distance (square level sets, no curvature)
Reported: ||R|| (grid mean of |F| on an M x M grid, M = 4 * side for N <= 512, else 2 * side; factor 2 as a check at N = 128, 256).
Usage: python3 dirty.py kind1,kind2,... N1 N2 ...
"""
import sys
import numpy as np


def build(N, kind):
    side = 2 * N
    off = N // 2                                   # index i <-> k = i - off
    k1, k2 = np.meshgrid(np.arange(side) - off, np.arange(side) - off, indexing="ij")
    c1 = np.clip(k1, 0, N - 1); c2 = np.clip(k2, 0, N - 1)
    d = np.maximum(np.abs(k1 - c1), np.abs(k2 - c2)) if kind == "sturm_inf" else np.hypot(k1 - c1, k2 - c2)
    theta = np.clip(1.0 - d / (N / 2.0), 0.0, 1.0)
    inside = (d == 0)
    if kind == "square":
        X = np.zeros_like(inside)
    elif kind in ("sturm", "sturm_inf"):
        a = np.array([np.sqrt(2) - 1, np.sqrt(3) - 1])
        X = np.mod(k1 * a[0] + k2 * a[1], 1.0) < theta
    elif kind == "random":
        rng = np.random.default_rng(1)
        X = rng.random(inside.shape) < theta
    else:
        raise ValueError(kind)
    return (inside | X), off


def wiener(mask, factor):
    M = factor * max(mask.shape)
    a = np.zeros((M, M), dtype=np.complex128)
    a[:mask.shape[0], :mask.shape[1]] = mask
    return float(np.mean(np.abs(np.fft.ifft2(a)))) * M * M


if __name__ == "__main__":
    kinds = sys.argv[1].split(",")
    print("N | kind | #R | ||R|| | ||R||/ln^2N | ||R||/ln^3N | grid factor | check (other factor)")
    for N in map(int, sys.argv[2:]):
        f = 4 if N <= 512 else 2
        for kind in kinds:
            R, _ = build(N, kind)
            v = wiener(R, f)
            chk = wiener(R, 2) if N in (128, 256) else float("nan")
            print(f"{N} | {kind} | {int(R.sum())} | {v:.3f} | {v / np.log(N) ** 2:.3f} | {v / np.log(N) ** 3:.4f} | {f} | {chk:.3f}",
                  flush=True)
