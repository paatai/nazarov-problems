"""Curated by Paata Ivanisvili

Lemma 3 of constructor_A2.md, d = 2, 1/p+1/q close to 2: hostile inputs for the plain Lipschitz cut-off (Part 1), namely
m point spikes of size one grid cell inside the transition layer, plus a tube crossing the layer, plus background 1.
As the resolution n grows, J(plain) must blow up like n^(2 sigma - 3) (sigma = 1/p+1/q > 3/2), while J(adapted) must stay bounded.
"""
import sys
import numpy as np
from lemma3_check import construction, dist_u, energy, normalize

def run(n, p, q, L=60.0, kind="spikes"):
    N = 3 * n
    I, Jx = np.indices((N, N))
    inR = (I // n == 1) & (Jx // n == 1)
    F = np.ones((N, N))
    if kind in ("spikes", "both"):
        for (a, b) in [(.05, .30), (.05, .62), (.45, .06), (.94, .5)]:
            i, j = n + int(a * n), n + int(b * n)
            F[i, j] += 2.5 * n * n
    if kind in ("tube", "both"):
        j = n + n // 2 + n // 8
        F[n - n // 4: n + n // 2, j] += 3.0 * n
    f, g = normalize(F ** (1 / p), np.where(inR, F ** (1 / q), 0), p, q, 1 / n)
    FF = f ** p + g ** q
    rects, th, ch = construction(FF, n, L)
    theta = 0.12
    eta = np.minimum(1, dist_u(n, rects) / theta)
    eta0 = np.minimum(1, dist_u(n, []) / theta)
    e, _ = energy(f, g, eta, n, 1 / theta); e0, s0 = energy(f, g, eta0, n, 1 / theta)
    # self-cell term: zero for the adapted cut-off on cells where eta is constant
    lipcell = np.zeros((N, N))
    lipcell[1:-1, 1:-1] = np.maximum.reduce([np.abs(eta[1:-1, 1:-1] - eta[2:, 1:-1]), np.abs(eta[1:-1, 1:-1] - eta[:-2, 1:-1]),
                                             np.abs(eta[1:-1, 1:-1] - eta[1:-1, 2:]), np.abs(eta[1:-1, 1:-1] - eta[1:-1, :-2])]) * n
    self1 = np.sum(f * g * lipcell) * (1 / n) ** 3 * 3
    layer = (eta0 > 0) & (eta0 < 1)
    self0 = np.sum((f * g)[layer]) * (1 / n) ** 3 * 3 / theta
    return len(ch), np.mean(eta[n:2 * n, n:2 * n] < 1 - 1e-9), e + self1, e0 + self0

if __name__ == "__main__":
    for kind in ("spikes", "tube", "both"):
        for (p, q) in [(1.25, 1.25), (1.05, 1.05)]:
            s = 1 / p + 1 / q
            for n in (16, 32, 64):
                m, vol, a, b = run(n, p, q, kind=kind)
                print(f"{kind:7s} sigma={s:.3f} n={n:4d}: chosen bad cubes {m:2d}, |eta!=1|={vol:.2f},  J(adapted)={a:9.2f}   J(plain)={b:10.2f}   n^(2sigma-3)={n**(2*s-3):8.2f}")
