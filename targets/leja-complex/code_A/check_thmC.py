"""Sanity check of Theorem C: Leja sequence for the closed unit disc started at x_0=a (interior).
Checks |Q(a)| >= ||Q||^{-4|a|/(1-|a|^2)} and Lambda_n <= (1+L')^{1+4|a|/(1-|a|^2)} + tau_a^{-1} L'."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

M = 20000
T = np.exp(2j * np.pi * (np.arange(M) + 0.5) / M)


def leja_disc(a, n):
    x = [a]
    S = np.log(np.abs(T - a))
    for _ in range(1, n):
        k = int(np.argmax(S))
        x.append(T[k])
        S = S + np.log(np.maximum(np.abs(T - T[k]), 1e-300))
    return np.array(x)


def lebesgue(x, Z):
    tot = np.zeros(len(Z))
    for k in range(len(x)):
        others = np.delete(x, k)
        tot += np.exp(np.sum(np.log(np.abs(Z[:, None] - others[None, :])), axis=1) - np.sum(np.log(np.abs(x[k] - others))))
    return tot.max()


for a in (0.3, 0.7, 0.9):
    s = 4 * a / (1 - a * a)
    ta = (1 - a) / (1 + a)
    for n in (16, 33, 64):
        x = leja_disc(a, n)
        Lam = lebesgue(x, T[::2])
        Lp = lebesgue(x[1:], T[::2])
        logQ = np.sum(np.log(np.abs(T[::2, None] - x[None, 1:])), axis=1)
        normQ = np.exp(logQ.max())
        Qa = np.prod(np.abs(a - x[1:]))
        print("a=%.1f n=%3d  Lambda=%8.2f  L'=%7.2f  bound=%10.3g  |Q(a)|=%.3g >= %.3g : %s"
              % (a, n, Lam, Lp, (1 + Lp) ** (1 + s) + Lp / ta, Qa, normQ ** (-s), Qa >= normQ ** (-s)), flush=True)
