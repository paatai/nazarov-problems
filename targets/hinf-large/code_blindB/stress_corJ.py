"""Stress test (evidence only) of Corollary J' (||g||_2^2 <= 3||f||_2^2) and Lemma L2 with the paper's Phi (s = 1).

Inputs: ||f||_2 = 1, very spiky analytic f (Szego kernels near the boundary, Riesz projections of narrow spikes, sums with
random signs), lambda down to 1e-5. Reuses the solver of lemma_L2_check.py. Single-threaded.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from lemma_L2_check import solve


def main():
    N = 4096
    z = np.exp(2j * np.pi * np.arange(N) / N)
    rng = np.random.default_rng(7)
    cases = []
    for r in [0.99, 0.995]:
        cases.append(('Szego r=%.3f' % r, np.sqrt(1 - r * r) / (1 - r * z)))
    for wdt in [2, 6]:
        u = np.zeros(N); u[:wdt] = 1.0
        uh = np.fft.fft(u); uh[N // 2:] = 0
        cases.append(('P+ spike w=%d' % wdt, np.fft.ifft(uh)))
    w = 0.99 * np.exp(2j * np.pi * rng.random(8))
    cases.append(('8 signed kernels r=.99', sum(rng.choice([-1, 1]) * np.sqrt(1 - abs(wj) ** 2) / (1 - np.conj(wj) * z) for wj in w)))
    worst = 0.0
    for label, f in cases:
        f = f / np.sqrt(np.mean(np.abs(f) ** 2))
        for lam in [1e-2, 1e-5]:
            g, k, G, res = solve(f, lam, 1.0, N)
            v = np.real(g * np.conj(G))
            g2 = np.mean(np.abs(g) ** 2)
            L2 = np.mean(v ** 2) + np.mean(v) ** 2
            worst = max(worst, g2 / 3)
            print('%-24s lam=%.0e  max|f|=%7.2f max|g|=%7.2f  ||g||^2=%.4f (<=3)  int v^2+(int v)^2=%.4f (<=pi^2/2=%.4f)  I(g)=%.4f (<=0.5)'
                  % (label, lam, np.max(np.abs(f)), np.max(np.abs(g)), g2, L2, np.pi ** 2 / 2,
                     np.mean(np.abs(g) * np.arctan(np.abs(g)) - 0.5 * np.log1p(np.abs(g) ** 2))))
    print('max ||g||^2/(3||f||^2) =', round(worst, 4))


if __name__ == '__main__':
    main()
