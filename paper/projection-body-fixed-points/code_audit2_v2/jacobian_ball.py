"""Spectrum and conditioning of the discrete Jacobian of (E) at psi = 1 (main.tex, line 936).

Uses the discretization of the paper (code/r8_solver.py, imported read-only; no bytecode is written into code/).
The Jacobian of F(psi) = psi(1 - s) - U(s) W(s) at psi = 1 is J = R - (diag(W 1) Um + diag(U 1) Wm), R the flip.
Claim checked: the eigenvalues are (-1)^k (1 - 2 P_{2k}(0)), not 1 - 2 P_{2k}(0); condition numbers for several N.

Usage: python3 jacobian_ball.py > jacobian_ball.out
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))

import numpy as np
from scipy.special import eval_legendre
from r8_solver import Ops


def jacobian(N):
    ops = Ops(N)
    one = np.ones(N + 1)
    R = np.eye(N + 1)[::-1]
    return R - (np.diag(ops.Wm @ one) @ ops.Um + np.diag(ops.Um @ one) @ ops.Wm)


def main():
    K = 12
    signed = [(-1) ** k * (1 - 2 * eval_legendre(2 * k, 0)) for k in range(K)]
    unsigned = [1 - 2 * eval_legendre(2 * k, 0) for k in range(K)]
    print("predicted (-1)^k(1-2P_2k(0)), k<12:", " ".join(f"{x:.6f}" for x in signed))
    for N in (24, 32, 40, 48, 64, 128, 256):
        J = jacobian(N)
        sv = np.linalg.svd(J, compute_uv=False)
        ev = np.linalg.eigvals(J)
        d_signed = max(np.min(np.abs(ev - x)) for x in signed)
        d_unsigned = max(np.min(np.abs(ev - x)) for x in unsigned)
        print(f"N={N:4d} cond2={sv[0] / sv[-1]:.3f} min|eig|={np.min(np.abs(ev)):.12f} "
              f"max dist of (-1)^k(1-2P_2k(0)) to spectrum={d_signed:.1e} "
              f"max dist of 1-2P_2k(0) to spectrum={d_unsigned:.3f}")


if __name__ == "__main__":
    main()
