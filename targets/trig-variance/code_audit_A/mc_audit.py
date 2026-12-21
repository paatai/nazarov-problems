"""Monte Carlo of E N and Var N for the random trigonometric polynomial on T^2 = R^2/(2 pi Z)^2 (audit code).

Field: f(x) = a_0/sqrt(2) + sum_{k in Lambda^+} (a_k cos k.x + b_k sin k.x), a_0, a_k, b_k i.i.d. N(0,1), where Lambda^+ is a
half-set of Lambda_L minus {0}. Its covariance is (1/2) sum_{k in Lambda_L} cos k.(x-y): the uniform spectral measure on
Lambda_L (cube |k|_inf <= L, the NS16 ensemble, or ball |k| <= L). Real coefficients and a half-set, unlike code_A, which takes
Re and Im of a complex sum over the full set. Counter: tri_count.count_components (crossed triangles), unlike code_A's
marching squares.

Usage: python3 mc_audit.py cube|ball L1,L2,... nsamples gridfactor seed
"""
import sys
import time
import numpy as np
from tri_count import count_components


def half_set(L, cutoff):
    ks = []
    for k1 in range(0, L + 1):
        for k2 in range(-L, L + 1):
            if k1 == 0 and k2 <= 0:
                continue
            if cutoff == "cube" or k1 * k1 + k2 * k2 <= L * L:
                ks.append((k1, k2))
    return np.array(ks, dtype=np.int64)


def sampler(L, cutoff, n, rng):
    ks = half_set(L, cutoff)
    i1, i2 = ks[:, 0] % n, ks[:, 1] % n
    phase = np.exp(1j * np.pi * (ks[:, 0] + ks[:, 1]) / n)
    while True:
        a = rng.standard_normal(len(ks))
        b = rng.standard_normal(len(ks))
        a0 = rng.standard_normal() / np.sqrt(2)
        c = a - 1j * b
        A = np.zeros((n, n), dtype=complex)
        A[i1, i2] = c
        A[0, 0] = a0
        V = np.real(np.fft.ifft2(A)) * n * n
        A[i1, i2] = c * phase
        Cn = np.real(np.fft.ifft2(A)) * n * n
        yield V, Cn


def stats(x):
    x = np.asarray(x, dtype=float)
    n = x.size
    mu = x.mean()
    var = x.var(ddof=1)
    m4 = np.mean((x - mu) ** 4)
    se_var = np.sqrt(max(m4 - var ** 2, 0.0) / n)
    return mu, x.std(ddof=1) / np.sqrt(n), var, se_var


if __name__ == "__main__":
    cutoff = sys.argv[1]
    Ls = [int(s) for s in sys.argv[2].split(",")]
    nsamp = int(sys.argv[3])
    gf = int(sys.argv[4])
    seed = int(sys.argv[5])
    rng = np.random.default_rng(seed)
    summary = open(f"out/mc_{cutoff}.txt", "a")
    for L in Ls:
        n = gf * L
        gen = sampler(L, cutoff, n, rng)
        counts = []
        t0 = time.time()
        for _ in range(nsamp):
            V, C = next(gen)
            counts.append(count_components(V, C))
        dt = time.time() - t0
        mu, se_mu, var, se_var = stats(counts)
        line = (f"cutoff={cutoff} L={L} n={n} samples={nsamp} seed={seed} EN={mu:.3f}+-{se_mu:.3f} VarN={var:.3f}+-{se_var:.3f} "
                f"VarN/L^2={var / L**2:.4f}+-{se_var / L**2:.4f} EN/L^2={mu / L**2:.4f} time={dt:.0f}s")
        print(line, flush=True)
        summary.write(line + "\n")
        summary.flush()
        open(f"out/counts_{cutoff}_L{L}.txt", "w").write(",".join(map(str, counts)) + "\n")
