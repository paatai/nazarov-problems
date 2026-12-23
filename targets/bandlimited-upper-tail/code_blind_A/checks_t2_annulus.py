# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for Section 7 of the blind reconstruction: the annulus alpha T <= |k| <= T on the flat torus T^2.

(1) (H3): largest eigenvalue of the Gram matrix of f_T / sigma_T at 1/T-separated points of T^2 (real, and complex x + i y with
    |y| = 1/T), against the maximal absolute row sum of the covariance.
(2) (H4): smallest eigenvalue of Cov (f, grad f / T) / sigma_T at D/T-separated points (square grid, and a random separated set).
(3) Lemma 7.1 for d = 1: zeros of f_T on the circles x_1 = const, against 2 floor(T).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

rng = np.random.default_rng(7)


def freqs(alpha, T):
    r = np.arange(-int(T), int(T) + 1)
    k = np.array([(a, b) for a in r for b in r])
    n2 = (k ** 2).sum(axis=1)
    return k[(n2 >= (alpha * T) ** 2 - 1e-9) & (n2 <= T * T + 1e-9)]


def grid(n):
    x = 2 * np.pi * np.arange(n) / n
    return np.array([(a, b) for a in x for b in x])


def separated(D, T, tries=4000):
    """random sequential set with pairwise flat distance >= D/T."""
    P = np.zeros((0, 2))
    for _ in range(tries):
        c = rng.uniform(0, 2 * np.pi, (1, 2))
        if len(P):
            d = np.abs(P - c)
            d = np.minimum(d, 2 * np.pi - d)
            if (d ** 2).sum(axis=1).min() < (D / T) ** 2:
                continue
        P = np.concatenate([P, c])
    return P


print("(1) (H3) at 1/T-separated grid points: alpha T #freq #points lam_max(real) lam_max(complex) max abs row sum")
for alpha in (0.5, 0.8):
    for T in (6, 12, 24):
        k = freqs(alpha, T)
        n = int(2 * np.pi * T)
        X = grid(n)
        E = np.exp(1j * X @ k.T)
        y = rng.standard_normal((len(X), 2))
        y /= np.linalg.norm(y, axis=1)[:, None] * T
        Ec = E * np.exp(-(y @ k.T))
        l1 = np.linalg.eigvalsh(E.conj().T @ E / len(k))[-1]
        l2 = np.linalg.eigvalsh(Ec.conj().T @ Ec / len(k))[-1]
        row = np.abs((E @ np.ones(len(k))).real / len(k)).sum()
        print(f"    {alpha:3.1f} {T:3d} {len(k):6d} {len(X):6d} {l1:9.3f} {l2:9.3f} {row:9.2f}", flush=True)

print("(2) (H4): alpha T D  grid: #points lam_min   random separated set: #points lam_min")
for alpha in (0.5, 0.8):
    for T in (15, 30):
        k = freqs(alpha, T)
        for D in (7, 9, 12, 16):
            res = []
            for X in (grid(int(2 * np.pi * T / D)), separated(D, T)):
                E = np.exp(1j * X @ k.T)
                F = np.concatenate([E, 1j * E * k[:, 0] / T, 1j * E * k[:, 1] / T], axis=0)
                C = (F @ F.conj().T).real / len(k)
                res += [len(X), np.linalg.eigvalsh(C)[0]]
            print(f"    {alpha:3.1f} {T:3d} {D:3d}   {res[0]:5d} {res[1]:8.4f}   {res[2]:5d} {res[3]:8.4f}", flush=True)

print("(3) zeros on circles x_1 = const: alpha T, maximum over 400 samples, bound 2 floor(T)")
for alpha, T in ((0.5, 15), (0.8, 15)):
    k = freqs(alpha, T)
    th = 2 * np.pi * np.arange(64 * T) / (64 * T)
    A = np.exp(1j * np.outer(th, k[:, 1]))
    mx = 0
    for _ in range(400):
        c = rng.standard_normal(len(k)) + 1j * rng.standard_normal(len(k))
        sg = np.sign((A @ c).real)
        mx = max(mx, int((sg != np.roll(sg, 1)).sum()))
    print(f"    {alpha:3.1f} {T:3d} {mx:4d} {2 * T:4d}", flush=True)
