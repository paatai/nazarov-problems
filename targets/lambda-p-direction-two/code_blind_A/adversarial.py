# Curated by Paata Ivanisvili
# Evidence only. For codes F in {0,1,2}^r we maximise E|f|^{-s} over unit vectors of L^2_F by gradient ascent on a fixed
# sample and evaluate the result on a fresh sample. P2 predicts a bound that does not depend on r when lambda_4(F), n and
# kappa are fixed. For comparison: the full cube {0,1}^k (no distance, lambda_4 grows), where the bound must fail.
# Run: OMP_NUM_THREADS=2 nice -n 10 python3 adversarial.py
import itertools

import numpy as np

from check_small_ball import field_code, is_sidon, min_dist, product_code

rng = np.random.default_rng(2026)


def sample(F, N):
    th = 2 * np.pi * rng.random((N, F.shape[1]))
    return np.exp(1j * th @ F.T)


def maximise(F, s, N=12000, steps=250, starts=4):
    A = sample(F, N)
    best = (0, None)
    for _ in range(starts):
        c = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
        c /= np.linalg.norm(c)
        lr = 0.3
        val = np.mean(np.abs(A @ c) ** (-s))
        for _ in range(steps):
            v = A @ c
            # gradient of mean |v|^{-s}, regularised to reduce the influence of single sample points
            w = -s * v / (np.abs(v) ** 2 + 1e-4) ** (s / 2 + 1)
            g = A.conj().T @ w / N
            g -= c * np.vdot(c, g)
            c2 = c + lr * g / (np.linalg.norm(g) + 1e-12)
            c2 /= np.linalg.norm(c2)
            val2 = np.mean(np.abs(A @ c2) ** (-s))
            if val2 > val:
                c, val = c2, val2
            else:
                lr *= 0.7
                if lr < 1e-4:
                    break
        if val > best[0]:
            best = (val, c)
    c = best[1]
    v = np.abs(sample(F, 200000) @ c)
    return np.mean(v ** (-s)), np.mean(v ** 4), np.mean(v <= 0.05), np.mean(v <= 0.01)


if __name__ == "__main__":
    s = 0.5
    F2 = field_code(3, 2)
    print("codes in {0,1,2}^r, s = 0.5")
    for L in (2, 3, 4, 6, 8):
        F = product_code(F2, L)
        m, f4, a, b = maximise(F, s)
        print(f"  r={F.shape[1]:2d} |F|={len(F):2d} dist={min_dist(F):2d} Sidon={is_sidon(F)}:"
              f" max E|f|^-s found {m:.3f}, ||f||_4^4={f4:.2f}, P(|f|<=.05)={a:.4f}, P(|f|<=.01)={b:.5f}")
    print("full cube {0,1}^k, f = prod (1+z_i)/sqrt2, s = 0.5")
    for k in (2, 4, 6, 8, 10):
        F = np.array(list(itertools.product((0, 1), repeat=k)))
        v = np.abs(np.prod((1 + np.exp(2j * np.pi * rng.random((400000, k)))) / np.sqrt(2), axis=1))
        print(f"  k={k:2d}: E|f|^-s = {np.mean(v ** (-s)):.3f}, P(|f|<=.05)={np.mean(v <= 0.05):.4f}, ||f||_4^4={1.5 ** k:.2f}")
