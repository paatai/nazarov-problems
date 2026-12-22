# Curated by Paata Ivanisvili
"""Evidence for the remark on critical chains (Section 8).  Floating point; not used in any proof.

S = {1/2, 3/2, ..., L - 1/2}; all integers in [-g, L + g], g = delta * L, are free.  Among all systems Psi_lambda (lambda in S) of
functions sum_n x_n e(-n t), n in [-g, L + g], that are biorthogonal to the exponentials with frequencies in S and vanish at +-1/2,
the smallest possible norm of b -> sum b_lambda Psi_lambda from l^2 to L^2(I) is 1 / s, where s is the smallest singular value of the matrix
(int_I e((mu - n) t) dt)_{mu in S, n} restricted to the subspace sum_n (-1)^n x_n = 0.  Printed: 1 / s.
"""
import numpy as np


def smallest_norm(L, g):
    S = np.arange(L) + 0.5
    n = np.arange(-g, L + g + 1)
    A = np.sinc(S[:, None] - n[None, :])
    v = (-1.0) ** (n % 2)
    v /= np.linalg.norm(v)
    A = A - np.outer(A @ v, v)
    return 1.0 / np.linalg.svd(A, compute_uv=False)[L - 1]


if __name__ == '__main__':
    lengths = [256, 512, 1024, 2048]
    for k in [2, 4, 6, 8]:
        print(f"delta = 2^-{k}: " + "  ".join(f"L = {L}: {smallest_norm(L, L >> k):.4f}" for L in lengths), flush=True)
    print("delta = 0   : " + "  ".join(f"L = {L}: {smallest_norm(L, 0):.4f}" for L in lengths), flush=True)
