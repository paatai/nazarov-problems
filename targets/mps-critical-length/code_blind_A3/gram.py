# Curated by Paata Ivanisvili
"""Smallest eigenvalue A of the Gram matrix of e(lambda t) on |t| <= L/2 (floating point, evidence only).
(a) random 1-separated sets with at most theta*R0 points in every interval of length R0, L = (1+theta)/2;
(b) lambda_j = (1+1/N) j on fixed lengths L < 1, where no uniform bound can hold."""
import numpy as np

rng = np.random.default_rng(3)


def bound(lam, L):
    d = np.subtract.outer(lam, lam)
    return np.linalg.eigvalsh(L * np.sinc(L * d))[0]


def member(R0, m, N, tight):
    """1-separated, lambda_{j+m} - lambda_j > R0, so at most m points in every closed interval of length R0."""
    lam = [0.0]
    while len(lam) < N:
        x = lam[-1] + 1
        if len(lam) >= m:
            x = max(x, lam[-m] + R0 + 1e-9)
        lam.append(x + (0 if rng.random() < tight else rng.exponential(0.3)))
    return np.array(lam)


print("(a) smallest A over 40 random sets of the class, L = (1+theta)/2")
for R0, m in ((3, 2), (5, 4), (8, 6), (8, 7), (2.5, 2)):
    theta = m / R0
    L = (1 + theta) / 2
    out = []
    for N in (25, 100, 400):
        out.append(min(bound(member(R0, m, N, tight), L) for tight in (1.0, 0.95, 0.8, 0.5) for _ in range(10)))
    print(f"R0 = {R0:3}, theta = {theta:.3f}, L = {L:.3f}: " + "  ".join(f"N={N}: {a:.2e}" for N, a in zip((25, 100, 400), out)))
print("(b) gaps 1+1/N")
for L in (0.95, 0.9, 0.8):
    print(f"L = {L}: " + "  ".join(f"N={N}: {bound((1 + 1 / N) * np.arange(N), L):.1e}" for N in (4, 8, 16, 32, 64, 128)))
