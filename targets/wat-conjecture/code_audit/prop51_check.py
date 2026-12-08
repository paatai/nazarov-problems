"""Hostile-audit cross-check of constructor_A.md Prop 5.1 on truncated lacunary products (evidence only).

B_K = prod_{k=2}^K M_{s_k}(z^{2^k}), s_k = 1 - 1/k^2.  Prop 5.1 (truncated): for 2^j <= n < 2^{j+1}, j < K,
|c_n| <= prod_{j<k<=K} s_k^n.  c_n = [z^n] B_K^n by DFT on |z| = r with sampling parameters different from code_A
(N = 2^17, r = 1 - 20/N; aliasing error <= r^N/(1-r^N) ~ e^{-20}).
Also checks the exact identity of the proof: c_n = [z^n] P * q(0) with P = prod_{k<=j} M_{s_k}(z^{2^k})^n.
Run: OMP_NUM_THREADS=1 python3 prop51_check.py
"""
import numpy as np

TWO_PI = 2 * np.pi


def lac(z, ks):
    out = np.ones_like(z, dtype=complex)
    for k in ks:
        s = 1 - 1 / k ** 2
        w = z ** (2 ** k)
        out *= (s - w) / (1 - s * w)
    return out


def main():
    N = 1 << 17
    r = 1 - 20 / N
    t = np.arange(N) * TWO_PI / N
    z = r * np.exp(1j * t)
    e = np.exp(-1j * t)
    for K in (6, 8):
        B = lac(z, range(2, K + 1))
        worst, worst_id = 0.0, 0.0
        for j in range(2, K):
            P = lac(z, range(2, j + 1))
            for n in sorted(set([2 ** j, 2 ** j + 1, 3 * 2 ** (j - 1), 2 ** (j + 1) - 1])):
                cn = np.mean((B * e) ** n) * r ** (-n)
                bound = np.prod([(1 - 1 / k ** 2) ** n for k in range(j + 1, K + 1)])
                pn = np.mean((P * e) ** n) * r ** (-n)
                worst = max(worst, abs(cn) / bound)
                worst_id = max(worst_id, abs(cn - pn * bound) / max(bound, 1e-300))
        print(f"K={K}: max |c_n|/bound = {worst:.4f} (<=1 predicted; code_A reports 0.738); "
              f"max |c_n - [z^n]P*q(0)|/bound = {worst_id:.1e} (0 predicted)")


if __name__ == "__main__":
    main()
