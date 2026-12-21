"""Resolution check for the crossed-triangle counter (audit code): the same random fields counted on grids n = g*L for
g in (16, 32, 64, 128). Reports, for each g, the fraction of samples whose count differs from the g = 128 count, and the
sample variance at each g (same fields, so differences are due to the counter only).

Usage: python3 resolution_check.py cube|ball L nsamples seed
"""
import sys
import numpy as np
from tri_count import count_components
from mc_audit import half_set


def values(L, cutoff, coef, n):
    ks, c = coef
    i1, i2 = ks[:, 0] % n, ks[:, 1] % n
    phase = np.exp(1j * np.pi * (ks[:, 0] + ks[:, 1]) / n)
    A = np.zeros((n, n), dtype=complex)
    A[i1, i2] = c[1:]
    A[0, 0] = c[0]
    V = np.real(np.fft.ifft2(A)) * n * n
    A[i1, i2] = c[1:] * phase
    C = np.real(np.fft.ifft2(A)) * n * n
    return V, C


if __name__ == "__main__":
    cutoff, L, ns, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = np.random.default_rng(seed)
    ks = half_set(L, cutoff)
    gs = (16, 32, 64, 128)
    counts = {g: [] for g in gs}
    for _ in range(ns):
        a = rng.standard_normal(len(ks))
        b = rng.standard_normal(len(ks))
        c = np.concatenate([[rng.standard_normal() / np.sqrt(2)], a - 1j * b])
        for g in gs:
            counts[g].append(count_components(*values(L, cutoff, (ks, c), g * L)))
    ref = np.array(counts[128])
    lines = []
    for g in gs:
        x = np.array(counts[g])
        lines.append(f"cutoff={cutoff} L={L} samples={ns} g={g}: frac(count != count at g=128)={np.mean(x != ref):.4f} "
                     f"mean(count - ref)={np.mean(x - ref):+.4f} VarN={x.var(ddof=1):.3f} EN={x.mean():.3f}")
    text = "\n".join(lines)
    print(text)
    open("out/resolution_check.txt", "a").write(text + "\n")
