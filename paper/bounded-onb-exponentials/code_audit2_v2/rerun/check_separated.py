"""Numerical checks for Theorem B (separated frequencies) and for the remark on step-one progressions.

  (1) the triangle weight w_T(x) = (2/3)(1 - (2/3)|x - 1/2|)_+ : mass, bounds, Fourier transform;
  (2) gamma_0 = pi (32/27)^(1/2) and the column-sum bound 16 pi^2/(27 gamma^2) = 1/2;
  (3) for gamma_0-separated sets (a progression and random sets): actual column sums of G - Id, the column-sum norm of
      G^(-1/2), the sup of the Loewdin basis on I (and on [-3, 4]), and the constant of Theorem B;
  (4) step-one progressions: for weights supported in 3I the smallest eigenvalue of the Gram matrix of e^{ijx}, j < N,
      tends to 0 like 1/N, below the bound 3 ||w||_inf / (N sin^2(r/2)), r = pi - 3/2.
Evidence only.  Run:  nice -n 10 python3 check_separated.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import time
import numpy as np
from scipy.integrate import quad

T0 = time.time()
OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_separated_output.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


def wT(x):
    return np.maximum(2 / 3 * (1 - 2 / 3 * np.abs(x - 0.5)), 0.0)


def gram_T(xis):
    D = xis[None, :] - xis[:, None]          # D[j, k] = xi_k - xi_j;  G[j, k] = <e_{xi_k}, e_{xi_j}>
    return np.exp(0.5j * D) * np.sinc(3 * D / (4 * np.pi)) ** 2


def inv_sqrt(G):
    lam, V = np.linalg.eigh(G)
    return (V * lam ** -0.5) @ V.conj().T, lam.min()


say("check_separated.py -- Theorem B and the step-one remark")
say("=" * 100)
say("(1) triangle weight")
mass = quad(wT, -1, 2, points=[0.5])[0]
say(f"mass = {mass:.15f}; max = {wT(np.array([0.5]))[0]:.6f} (2/3); min over I = {wT(np.array([0.0, 1.0])).min():.6f} (4/9)")
for t in [0.3, 1.0, 3.42, 10.0, 37.7]:
    re = quad(lambda x: wT(x) * np.cos(t * x), -1, 2, points=[0.5], limit=400)[0]
    im = quad(lambda x: wT(x) * np.sin(t * x), -1, 2, points=[0.5], limit=400)[0]
    closed = np.exp(0.5j * t) * (np.sin(0.75 * t) / (0.75 * t)) ** 2
    say(f"  t = {t:6.2f}: |quadrature - e^(it/2)(sin(3t/4)/(3t/4))^2| = {abs(re + 1j * im - closed):.2e}")

say()
say("(2) constants")
g0 = np.pi * np.sqrt(32 / 27)
eta = 16 * np.pi ** 2 / (27 * g0 ** 2)
m, M = 4 / 9, 2 / 3
say(f"gamma_0 = pi (32/27)^(1/2) = {g0:.6f};  16 pi^2/(27 gamma_0^2) = {eta:.6f}")
say(f"C = max{{(M/m)^1/2, 2^1/2 (mM)^1/4}} = max{{{np.sqrt(M / m):.6f}, {np.sqrt(2) * (m * M) ** 0.25:.6f}}}")
say(f"2 pi normalisation: gamma_0/(2 pi) = {g0 / (2 * np.pi):.6f} = (8/27)^(1/2) = {np.sqrt(8 / 27):.6f}")

say()
say("(3) gamma_0-separated sets")
rng = np.random.default_rng(2026)
sets = [("progression of step gamma_0, N = 400", g0 * np.arange(400))]
for seed in range(3):
    gaps = g0 + 2.0 * rng.random(199)
    sets.append((f"random gaps in [gamma_0, gamma_0 + 2], N = 200, set {seed + 1}", np.concatenate([[0.0], np.cumsum(gaps)])))
xI = np.linspace(0, 1, 12001)
for name, xis in sets:
    G = gram_T(xis)
    col = np.abs(G - np.eye(len(xis))).sum(axis=0).max()
    A, lmin = inv_sqrt(G)
    normA = np.abs(A).sum(axis=0).max()
    sup = np.abs(np.exp(1j * np.outer(xI, xis)) @ A).max()
    Cact = max(np.sqrt(M / m), sup * (m * M) ** 0.25)
    say(f"  {name}: max column sum {col:.4f} (<= 1/2), ||G^-1/2||_1->1 = {normA:.4f} (<= {1 / np.sqrt(1 - col):.4f}"
        f" <= 2^1/2), lambda_min = {lmin:.4f}, sup_I |u| = {sup:.4f}, constant {Cact:.6f}")
xis = g0 * np.arange(100)
A, _ = inv_sqrt(gram_T(xis))
xx = np.linspace(-3, 4, 28001)
say(f"  progression of step gamma_0, N = 100: sup over [-3, 4] of the Loewdin basis = "
    f"{np.abs(np.exp(1j * np.outer(xx, xis)) @ A).max():.4f} (bound 2^1/2 = 1.4142)")

say()
say("(4) step-one progressions e^{ijx}, j < N: smallest eigenvalue of the Gram matrix in L^2(w)")
r = np.pi - 1.5
s2 = np.sin(r / 2) ** 2
say(f"r = pi - 3/2 = {r:.6f}, bound 3 ||w||_inf/(N sin^2(r/2)) = {3 / s2:.4f} ||w||_inf / N")
say(f"{'N':>6} {'w = 1_[-1,2]':>14} {'bound':>9} {'w = w_T':>12} {'bound':>9}")
for N in [8, 16, 32, 64, 128, 256, 512]:
    k = np.arange(N)
    D = (k[None, :] - k[:, None]).astype(float)
    with np.errstate(divide="ignore", invalid="ignore"):
        G1 = np.where(D == 0, 3.0, (np.exp(2j * D) - np.exp(-1j * D)) / (1j * D))
    l1 = np.linalg.eigvalsh(G1).min()
    l2 = np.linalg.eigvalsh(gram_T(k.astype(float))).min()
    say(f"{N:6d} {l1:14.3e} {3 / (N * s2):9.4f} {l2:12.3e} {3 * (2 / 3) / (N * s2):9.4f}")
say()
say(f"total time {time.time() - T0:.1f} s")
OUT.close()
