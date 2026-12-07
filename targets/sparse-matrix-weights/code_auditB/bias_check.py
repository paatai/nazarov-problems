"""Hostile audit B: the second-moment game of DP26 Lemma 10 (lem:binary), independent of code_B.

Z_0 = 0, Z_{j+1} = (Z_j + a_j) sqrt(1 + w_{j+1} a_j), w fair signs, predictable a_j in [0, 1/4].
E Z_{j+1}^2 = E (Z_j + a_j)^2 and, for constant a, E Z_{j+1} = kappa_a (E Z_j + a), kappa_a = (sqrt(1+a) + sqrt(1-a)) / 2.

1. exact best constant bias (grid of 1000 values of a)
2. Monte Carlo of explicit feedback rules a(z) = min(1/4, c / z), and a(z) = 1/4 below z0, c/z above
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

Ns = [16, 64, 256, 1024, 4096]


def const_best(N, na=1000):
    A = np.linspace(0.25 / na, 0.25, na)
    k = 0.5 * (np.sqrt(1 + A) + np.sqrt(1 - A))
    EZ = np.zeros(na); EZ2 = np.zeros(na)
    for _ in range(N):
        EZ2 = EZ2 + 2 * A * EZ + A * A
        EZ = k * (EZ + A)
    i = np.argmax(EZ2)
    return EZ2[i] / N, A[i]


def mc(rule, N, paths, seed):
    rng = np.random.default_rng(seed)
    Z = np.zeros(paths)
    out = {}
    for j in range(1, N + 1):
        a = rule(Z)
        w = rng.integers(0, 2, paths) * 2 - 1
        Z = (Z + a) * np.sqrt(1 + w * a)
        if j in Ns:
            z2 = Z * Z
            out[j] = (z2.mean() / j, z2.std(ddof=1) / np.sqrt(paths) / j)
    return out


if __name__ == "__main__":
    print("exact best constant bias: N, max_a E Z_N^2 / N, argmax a")
    for N in Ns:
        v, a = const_best(N)
        print(f"  N={N:5d}: {v:.4f}  a*={a:.4f}")
    rules = {}
    for c in (4.0, 8.0, 16.0, 32.0):
        rules[f"min(1/4,{c:g}/z)"] = (lambda c: (lambda Z: np.minimum(0.25, c / np.maximum(Z, 1e-12))))(c)
    paths = 100000
    print(f"Monte Carlo, {paths} paths: E Z_N^2 / N (standard error)")
    for name, rule in rules.items():
        res = mc(rule, max(Ns), paths, seed=12345)
        print(f"  {name:16s} " + "  ".join(f"N={N}: {res[N][0]:.3f}({res[N][1]:.3f})" for N in Ns), flush=True)
