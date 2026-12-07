"""Sanity checks for blind_reconstruction_A.md (evidence only).

(1) Exact P(simple random walk on Z^d stays in {|x|_inf <= r} for times 0..n-1) by dynamic programming,
    compared with the eigenfunction lower bound rho_r^n, rho_r = cos(pi/(2r+2)).
(2) Exact size of the space-time cone K_L = {(x,j): 0 <= j <= L-1, |x|_1 <= j} versus the bound 2^d L^(d+1).
"""
import itertools
import math

import numpy as np


def stay_probabilities(d, r, n_max):
    side = 2 * r + 1
    p = np.zeros((side,) * d)
    p[(r,) * d] = 1.0
    out = []
    for n in range(n_max + 1):
        out.append(p.sum())
        q = np.zeros_like(p)
        for axis in range(d):
            sl_from = [slice(None)] * d
            sl_to = [slice(None)] * d
            sl_from[axis] = slice(0, side - 1)
            sl_to[axis] = slice(1, side)
            q[tuple(sl_to)] += p[tuple(sl_from)] / (2 * d)
            q[tuple(sl_from)] += p[tuple(sl_to)] / (2 * d)
        p = q
    return out


def cone_size(d, L):
    def ball(j):
        return sum(1 for x in itertools.product(range(-j, j + 1), repeat=d) if sum(map(abs, x)) <= j)
    return sum(ball(j) for j in range(L))


if __name__ == "__main__":
    for d in (1, 2, 3):
        for r in (1, 2, 4, 8):
            rho = math.cos(math.pi / (2 * r + 2))
            probs = stay_probabilities(d, r, 80)  # probs[k] = P(A_{k+1}) = P(gamma_0..gamma_k in box)
            worst = min(probs[k] / rho ** (k + 1) for k in range(81))
            rate = -(math.log(probs[80]) - math.log(probs[60])) / 20
            print(f"d={d} r={r}: min_(1<=n<=81) P(A_n)/rho^n = {worst:.4f} (>= 1 expected); "
                  f"empirical rate {rate:.5f} vs -ln rho = {-math.log(rho):.5f}")
    for d in (1, 2, 3):
        for L in (1, 2, 5, 8):
            k = cone_size(d, L)
            print(f"d={d} L={L}: |K_L| = {k} <= 2^d L^(d+1) = {2 ** d * L ** (d + 1)}: {k <= 2 ** d * L ** (d + 1)}")
