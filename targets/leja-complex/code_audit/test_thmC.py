"""Theorem C replay: Leja sequence on a 2-D polar grid of the closed unit disc (interior points included),
started at x_0 = a.  Checks: (1) x_k lands on the boundary circle for k >= 1; tau_a-Leja ratio on the circle;
(2) |Q(a)| >= ||Q||^{-4|a|/(1-|a|^2)}, ||Q|| <= 1 + L', and Lambda_n <= (1+L')^{1+4|a|/(1-|a|^2)} + L'/tau_a.
Evidence only.  Single-threaded."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

np.seterr(divide="ignore")
Mt = 4000
radii = np.concatenate([np.linspace(0.0, 0.99, 100), [1.0]])
G = np.concatenate([rr * np.exp(2j * np.pi * (np.arange(Mt) + 0.5 * (i % 2)) / Mt) for i, rr in enumerate(radii)])
T = np.exp(2j * np.pi * (np.arange(16000) + 0.25) / 16000)  # fine circle for norms / Lebesgue constants


def lebesgue_on(x, Z):
    L = np.log(np.abs(Z[None, :] - x[:, None]))
    S = L.sum(axis=0)
    Dm = np.log(np.abs(x[:, None] - x[None, :]))
    np.fill_diagonal(Dm, 0.0)
    W = Dm.sum(axis=1)
    fin = np.isfinite(S)
    return float(np.exp(S[None, fin] - L[:, fin] - W[:, None]).sum(axis=0).max())


for a in (0.3 + 0j, 0.7j, -0.9 + 0j, 0.5 * np.exp(1j)):
    A = abs(a)
    s = 4 * A / (1 - A * A)
    ta = (1 - A) / (1 + A)
    x = [a]
    lp = np.log(np.abs(G - a))
    worst_ratio = np.inf
    for k in range(1, 65):
        i = int(np.argmax(lp))
        xk = G[i]
        if k >= 2:
            # tau_a-Leja ratio of x_k for the sequence (x_1, x_2, ...) on the circle
            xs = np.array(x[1:])
            num = np.sum(np.log(np.abs(xk - xs)))
            den = np.max(np.sum(np.log(np.abs(T[:, None] - xs[None, :])), axis=1))
            worst_ratio = min(worst_ratio, np.exp(num - den))
        x.append(xk)
        lp = lp + np.log(np.abs(G - xk))
    x = np.array(x)
    mods = np.abs(x[1:])
    print("a=%s: min |x_k| (k>=1) = %.6f ; min tau_a-ratio = %.4f >= tau_a = %.4f : %s"
          % (np.round(a, 3), mods.min(), worst_ratio, ta, worst_ratio >= ta * (1 - 1e-6)))
    for n in (8, 17, 32, 65):
        xn = x[:n]
        Lam = lebesgue_on(xn, T)
        Lp = lebesgue_on(xn[1:], T)
        logQ = np.sum(np.log(np.abs(T[:, None] - xn[None, 1:])), axis=1)
        nQ = np.exp(logQ.max())
        Qa = np.prod(np.abs(a - xn[1:]))
        bound = (1 + Lp) ** (1 + s) + Lp / ta
        print("   n=%2d Lambda=%7.2f L'=%7.2f ||Q||=%7.2f<=1+L':%s |Q(a)|=%.3g >= ||Q||^-s=%.3g:%s  Lambda<=bound(%.3g):%s"
              % (n, Lam, Lp, nQ, nQ <= 1 + Lp + 1e-9, Qa, nQ ** (-s), Qa >= nQ ** (-s), bound, Lam <= bound))
