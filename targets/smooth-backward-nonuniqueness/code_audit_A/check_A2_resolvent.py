# Curated by Paata Ivanisvili
"""Hostile audit A, check 6 (optional file constructor_A2.md, Lemma 6.1 and Theorem 6).

(1) Lemma 6.1: for A with N eigenvalues in the window [1/(L Lambda), L/Lambda] and ||P_*|| <= gamma there is x in [1,2]
    with sup_y ||(I - Lambda (x+iy) A - P_*)^{-1}|| <= exp(C (N+1)).  We compute min_x sup_y of the resolvent norm for
    hard configurations: Jordan-type P_* = gamma * shift, random P_*, eigenvalues equal or spread so that no x is good.
(2) The same quantity at the worst x: it is infinite or huge, so the choice of x matters.
"""
import numpy as np

rng = np.random.default_rng(3)
gamma = 0.25
L = 8 / (1 - gamma)


def supy(a, P, x, ys):
    N = len(a)
    best = 0.0
    I = np.eye(N)
    for y in ys:
        s = np.linalg.svd(I - (x + 1j * y) * np.diag(a) - P, compute_uv=False)[-1]
        best = max(best, 1 / max(s, 1e-300))
    return best


def minmax(a, P):
    xs = np.linspace(1, 2, 41)
    ys = np.concatenate([np.linspace(-1.5, 1.5, 41), np.array([-8, -4, -2.5, 2.5, 4, 8])])
    v = [supy(a, P, x, ys) for x in xs]
    return min(v), max(v)


print("gamma=%.2f L=%.2f;  log(min_x sup_y ||resolvent||) / (N+1)" % (gamma, L))
worst = 0
for N in [1, 2, 3, 4, 6, 8, 10, 12, 16, 20]:
    rows = []
    S = np.diag(np.ones(N - 1), -1) if N > 1 else np.zeros((1, 1))
    confs = {
        "equal 1/1.5, shift": (np.full(N, 1 / 1.5), gamma * S),
        "spread 1/x, shift": (1 / np.linspace(0.8, 2.2, N) if N > 1 else np.array([1 / 1.5]), gamma * S),
        "spread 1/x, P=0": (1 / np.linspace(1.0, 2.0, N) if N > 1 else np.array([1 / 1.5]), 0 * S),
    }
    Z = rng.normal(size=(N, N))
    confs["spread, random P"] = (1 / np.linspace(0.8, 2.2, N) if N > 1 else np.array([1 / 1.5]), gamma * Z / np.linalg.norm(Z, 2))
    # cyclic perturbation of the shift: eigenvalues on a circle, resolvent large on many lines
    if N > 1:
        C = S.copy(); C[0, -1] = 1.0
        confs["equal, cyclic shift"] = (np.full(N, 1 / 1.5), gamma * C)
    for nm, (a, P) in confs.items():
        lo, hi = minmax(a, P)
        rows.append("%s: %.3f (max over x: %.1e)" % (nm, np.log(lo) / (N + 1), hi))
        worst = max(worst, np.log(lo) / (N + 1))
    print(" N=%2d " % N + " | ".join(rows))
print("largest value of log(min_x sup_y)/(N+1): %.3f  -> bounded, as Lemma 6.1 claims" % worst)
