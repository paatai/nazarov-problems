"""1D sanity check of Proposition D2 (first inequality) and of the transport identity behind it. Evidence only.

K = [-1,1], M = uncentered maximal operator over intervals. For random f >= 0 on a grid, at several levels t:
  U = {Mf > t} (union of open intervals I), E = {f > t}, and on each component I = (a,b) of U the coverage of the
  average of maximal centred intervals is rho(y) = 1/2 log(|I|^2 / ((y-a)(b-y))) (Proposition D6 with n = 1, rescaled).
Checks:  int (f-t)_+ rho <= int (t-f)_+ rho   (from <f>_{S(c)} <= t), and
         kappa_1 Phi(t)/t <= int_{U minus E} rho, kappa_1 = log 2,
and prints the ratio of the two sides of the second inequality (must be >= 1 up to discretisation error).
"""
import numpy as np

rng = np.random.default_rng(7)
N = 1600
x = np.linspace(-4.0, 4.0, N + 1)
xm = 0.5 * (x[1:] + x[:-1])
h = x[1] - x[0]


def maximal_uncentered(fv):
    F = np.concatenate([[0.0], np.cumsum(fv) * h])
    i = np.arange(N)[:, None]
    j = np.arange(N)[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        A = (F[j + 1] - F[i]) / ((j + 1 - i) * h)  # average over cells i..j
    A[j < i] = -np.inf
    B = np.maximum.accumulate(A[:, ::-1], axis=1)[:, ::-1]  # B[i,k] = max_{j>=k} A[i,j]
    Mf = np.empty(N)
    best = np.full(N, -np.inf)
    for k in range(N):
        best[k] = np.max(B[: k + 1, k])
    Mf[:] = best
    return Mf


def random_f():
    fv = np.zeros(N)
    for _ in range(rng.integers(1, 5)):
        c, w, a = rng.uniform(-2, 2), rng.uniform(0.1, 0.8), rng.uniform(0.3, 1.0)
        fv += a * np.clip(1 - np.abs(xm - c) / w, 0, None) ** rng.uniform(0.3, 2.0)
    if rng.random() < 0.5:
        fv = np.minimum(fv, rng.uniform(0.3, 1.0) * fv.max())  # flat tops
    return fv


def components(mask):
    out, k = [], 0
    while k < N:
        if mask[k]:
            s = k
            while k < N and mask[k]:
                k += 1
            out.append((x[s], x[k]))
        else:
            k += 1
    return out


worst = np.inf
worst_tr = -np.inf
n_levels = 0
for trial in range(60):
    fv = random_f()
    Mf = maximal_uncentered(fv)
    for t in np.linspace(0.05, 0.95, 10) * fv.max():
        U = Mf > t
        E = fv > t
        if U[0] or U[-1]:
            continue  # U is cut off by the computational domain; the closed form for rho would be wrong
        n_levels += 1
        rho = np.zeros(N)
        for a, b in components(U):
            inside = (xm > a) & (xm < b)
            rho[inside] = 0.5 * np.log((b - a) ** 2 / ((xm[inside] - a) * (b - xm[inside])))
        lhs_tr = np.sum(np.clip(fv - t, 0, None) * rho) * h
        rhs_tr = np.sum(np.clip(t - fv, 0, None) * rho) * h
        Phi = np.sum(np.clip(fv - t, 0, None)) * h
        rhs = np.sum(rho[U & ~E]) * h
        worst_tr = max(worst_tr, lhs_tr - rhs_tr)
        if Phi > 1e-9:
            worst = min(worst, rhs / (np.log(2) * Phi / t))
print(f"levels tested (U inside the domain): {n_levels}")
print(f"max over tests of [int (f-t)+ rho - int (t-f)+ rho] = {worst_tr:.3e}  (should be <= 0 up to O(h))")
print(f"min over tests of int_(U-E) rho / (log2 Phi/t)      = {worst:.4f}  (should be >= 1)")
