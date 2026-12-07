"""Multiscale localized terms T_{a,b} = int_{D_{a,b}} |F_R * nu_{v,a,b}| (constructor_B.md, sections 2-4), evidence only.

Window: w(k) = betahat((k1-v1)/L1) betahat((k2-v2)/L2), betahat(xi) = (sin(pi xi/8)/(pi xi/8))^2, L1 = 2^a, L2 = 2^b.
D_{a,b} = {2^{-a-1} <= ||t1|| < 2^{-a}} x {2^{-b-1} <= ||t2|| < 2^{-b}}.
Theorem A of constructor_B.md: ||R|| >= (1/4) sum_{a,b} T_{a,b} (any centres v, one per pair).
All integrals are grid means of |F| over an M x M grid (Riemann sums).
Usage: python3 multiscale2d.py N1 N2 ...
"""
import sys
import numpy as np

sys.path.insert(0, "../code_A")
from cusps import lattice_set, g_flat  # noqa: E402


def betahat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def field(coef, M):
    a = np.zeros((M, M), dtype=np.complex128)
    a[:coef.shape[0], :coef.shape[1]] = coef
    return np.fft.ifft2(a) * (M * M)          # F(t) at t = (j1/M, j2/M), up to a unimodular factor


def shell_mask(M, a):
    t = np.minimum(np.arange(M), M - np.arange(M)) / M     # ||t||
    return (t >= 2.0 ** (-a - 1)) & (t < 2.0 ** (-a))


def terms(mask, origin, v, amax, M):
    """mask[i1,i2] = 1 iff (i1 - origin, i2 - origin) in R. Returns dict (a,b) -> T_{a,b} and ||R||."""
    n1, n2 = mask.shape
    k1 = np.arange(n1) - origin - v[0]
    k2 = np.arange(n2) - origin - v[1]
    F = field(mask.astype(float), M)
    total = float(np.mean(np.abs(F)))
    out = {}
    shells = {a: shell_mask(M, a) for a in range(1, amax + 1)}
    for a in range(1, amax + 1):
        w1 = betahat(k1 / 2.0 ** a)
        for b in range(1, amax + 1):
            w2 = betahat(k2 / 2.0 ** b)
            G = field(mask * np.outer(w1, w2), M)
            reg = np.outer(shells[a], shells[b])
            out[(a, b)] = float(np.sum(np.abs(G) * reg)) / (M * M)
    return out, total


def report(name, mask, origin, v, N, M):
    amax = int(np.log2(N)) - 1
    T, total = terms(mask, origin, v, amax, M)
    s = sum(T.values())
    diag = [T[(a, a)] for a in range(1, amax + 1)]
    print(f"{name}: N={N} ||R||={total:.3f} ln^2N={np.log(N)**2:.2f}  (1/4)sum T={s/4:.3f}  "
          f"sum T/||R||={s/total:.3f}  T_aa={[round(x, 4) for x in diag]}", flush=True)
    return T, total


if __name__ == "__main__":
    for N in map(int, sys.argv[1:]):
        M = 4 * (3 * N + 1)
        sq = lattice_set(N, lambda s: -np.ones_like(np.asarray(s, float)))
        wo = lattice_set(N, g_flat)
        Ts, _ = report("square [0,N]^2", sq, N, (0, 0), N, M)
        To, _ = report("Example O     ", wo, N, (0, 0), N, M)
        amax = int(np.log2(N)) - 1
        print("  T_{a,b}(Example O)/T_{a,b}(square), rows a=1..amax, cols b=1..amax:")
        for a in range(1, amax + 1):
            print("   ", " ".join(f"{To[(a, b)] / Ts[(a, b)]:.3f}" for b in range(1, amax + 1)))
