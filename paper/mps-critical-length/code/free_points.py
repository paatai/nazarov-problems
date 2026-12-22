# Curated by Paata Ivanisvili
"""Evidence for the remark on critical chains (Section 8).  Floating point; not used in any proof.

S = {1/2, 3/2, ..., L - 1/2} lies between two runs of integers; the free integers are 0, 1, ..., L.  Psi_lambda (lambda in S) is the
unique function sum_{0<=n<=L} x_n e(-n t) with int_I Psi_lambda(t) e(mu t) dt = delta_{lambda mu} for mu in S and Psi_lambda(+-1/2) = 0.
Its transform is c sin(pi y) prod_{mu != lambda}(y - mu) / prod_{0<=n<=L}(y - n), so x_n = c pi (-1)^n * residue at n.
Printed: the norm of b -> sum b_lambda Psi_lambda from l^2 to L^2(I), i.e. the largest singular value of the matrix (x_n),
and, as a check, the largest error of the biorthogonality relations and of the condition at +-1/2.
"""
import numpy as np


def coefficients(L):
    S = np.arange(L) + 0.5
    n = np.arange(L + 1)
    X = np.empty((L + 1, L))
    logdiff = np.abs(n[:, None] - n[None, :]) + np.eye(L + 1)
    log_den = np.log(logdiff).sum(1)
    sign_den = np.prod(np.sign(n[:, None] - n[None, :]) + np.eye(L + 1), axis=1)
    for j, lam in enumerate(S):
        oth = np.delete(S, j)
        log_c = np.log(np.abs(lam - n)).sum() - np.log(np.abs(lam - oth)).sum() - np.log(abs(np.sin(np.pi * lam)))
        sign_c = np.prod(np.sign(lam - n)) * np.prod(np.sign(lam - oth)) * np.sign(np.sin(np.pi * lam))
        A = n[:, None] - oth[None, :]
        X[:, j] = np.pi * (-1.0) ** n * sign_c * np.prod(np.sign(A), axis=1) * sign_den \
            * np.exp(log_c + np.log(np.abs(A)).sum(1) - log_den)
    return S, n, X


if __name__ == '__main__':
    for L in [8, 32, 128, 512]:
        S, n, X = coefficients(L)
        err = np.abs(np.sinc(S[:, None] - n[None, :]) @ X - np.eye(L)).max()
        end = np.abs(((-1.0) ** n) @ X).max()
        print(f"L = {L:4d}: norm = {np.linalg.norm(X, 2):.4f}   (biorthogonality error {err:.1e}, value at the end points {end:.1e})", flush=True)
