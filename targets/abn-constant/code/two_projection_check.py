"""
Finite-dimensional sanity check (evidence only) of the two-projection identities
  C  = sup ||f||^2 / (||(I-P)f||^2 + ||(I-Q)f||^2) = 1/(1-||PQ||),
  C' = sup_{f in ran P} ||Qf||^2 / ||(I-Q)f||^2   = ||PQ||^2/(1-||PQ||^2),
and of the explicit near-extremal vector f = x + Qx/||Qx|| (x unit in ran P), whose ratio is
  (||(I-P)f||^2 + ||(I-Q)f||^2)/||f||^2 <= 1 - ||Qx||.
"""
import numpy as np

rng = np.random.default_rng(0)


def rand_proj(n, k):
    A = rng.standard_normal((n, k)) + 1j * rng.standard_normal((n, k))
    Qm, _ = np.linalg.qr(A)
    return Qm @ Qm.conj().T, Qm


worst = 0.0
for trial in range(200):
    n = int(rng.integers(4, 30))
    k1, k2 = int(rng.integers(1, n // 2 + 1)), int(rng.integers(1, n // 2 + 1))
    P, UP = rand_proj(n, k1)
    Q, UQ = rand_proj(n, k2)
    gamma = np.linalg.norm(P @ Q, 2)
    lam_min = np.linalg.eigvalsh(2 * np.eye(n) - P - Q).min()
    C_num, C_formula = 1 / lam_min, 1 / (1 - gamma)
    # C' via the compression of Q to ran P: largest eigenvalue s of UP^* Q UP, C' = s/(1-s)
    s = np.linalg.eigvalsh(UP.conj().T @ Q @ UP).max()
    Cp_num, Cp_formula = s / (1 - s), gamma ** 2 / (1 - gamma ** 2)
    # explicit vector: x = top eigenvector of UP^* Q UP mapped into ran P
    w, V = np.linalg.eigh(UP.conj().T @ Q @ UP)
    x = UP @ V[:, -1]
    t = np.linalg.norm(Q @ x)
    f = x + Q @ x / t
    ratio = (np.linalg.norm(f - P @ f) ** 2 + np.linalg.norm(f - Q @ f) ** 2) / np.linalg.norm(f) ** 2
    err = max(abs(C_num - C_formula) / C_formula, abs(Cp_num - Cp_formula) / max(Cp_formula, 1e-300),
              max(0.0, ratio - (1 - t)), abs(t - gamma))
    worst = max(worst, err)
print("200 random pairs of projections: max relative discrepancy = %.3e" % worst)
assert worst < 1e-8
