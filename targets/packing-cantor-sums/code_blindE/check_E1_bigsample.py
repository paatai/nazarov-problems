"""Repeat the E1 identity check at small r with 10x more samples and 3 seeds (is the ~-0.5% gap noise?)."""
import math

import numpy as np

import check_E1_E2_E3 as C


def via_and_direct(a, b, r, NX, NY, seed, JK=60):
    C.rng = np.random.default_rng(seed)
    As = np.sort(C.sample_diff(a, NX))
    Bv = C.sample_diff(b, NY)
    Xs = np.sort((1 - a) + a * C.sample_diff(a, NX))
    Yv = (1 - b) - b * C.sample_diff(b, NY)
    direct = C.prob_abs_le(As, -Bv, 1.0, r)
    via = 0.0
    for j in range(JK):
        for k in range(JK):
            w = 2.0 ** (-j - k) / 8
            lam, rho = b ** k / a ** j, r / a ** j
            if lam < 1 - 2 * a - rho or lam > (1 + rho) / (1 - 2 * b):
                G = 0.0
            elif a ** j <= r and b ** k <= r:
                G = 1.0
            else:
                G = C.prob_abs_le(Xs, Yv, lam, rho)
            if a ** j * (1 - 2 * a) + b ** k * (1 - 2 * b) > r:
                S = 0.0
            elif a ** j + b ** k <= r:
                S = 1.0
            else:
                S = C.prob_sum_le(Xs, Yv, a ** j, b ** k, r)
            via += w * (G + S)
    return direct, via


if __name__ == "__main__":
    for a, b in [(0.3, 0.1), (0.25, 0.2)]:
        for seed in [1, 2, 3]:
            d, v = via_and_direct(a, b, 0.003, NX=4_000_000, NY=2_000_000, seed=seed)
            print(f"a={a} b={b} r=0.003 seed={seed}: direct={d:.6f} via={v:.6f} rel.diff={(v - d) / d:+.4f}", flush=True)
