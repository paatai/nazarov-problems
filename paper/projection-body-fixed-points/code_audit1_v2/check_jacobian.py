"""Jacobian of (E) at psi = 1 in the blind reconstruction's discretization (paper audit 1, version 2).

J is the discrete derivative of psi -> psi(1-s) - U(s)W(s) at psi = 1 on Chebyshev-Lobatto values; P is the
reflection s -> 1-s on the nodes, so P J discretizes I - pi^{-1} F (eigenvalues 1 - 2 P_2k(0)). In the monomial
basis J = R - A is triangular (A t^k = 2|P_2k(0)| t^k, R t^k = (1-t)^k), so its eigenvalues are
(-1)^k (1 - 2 P_2k(0)). Prints cond_2(J) and the eigenvalues of J and of P J for several N.

Run: python3 -B check_jacobian.py
"""
import os
import sys
from math import comb

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np  # noqa: E402
from r8_solver import Ops  # noqa: E402

pred_PJ = np.array([1 - 2 * (-1) ** k * comb(2 * k, k) / 4 ** k for k in range(12)])
pred_J = np.array([(-1) ** k * p for k, p in enumerate(pred_PJ)])
for N in (24, 32, 40, 48, 64, 96):
    ops = Ops(N)
    one = np.ones(N + 1)
    W, U = ops.Wm @ one, ops.Um @ one
    P = np.eye(N + 1)[::-1]
    J = P - U[:, None] * ops.Wm - W[:, None] * ops.Um
    sv = np.linalg.svd(J, compute_uv=False)
    eJ = np.linalg.eigvals(J)
    ePJ = np.linalg.eigvals(P @ J)

    def match(ev, pred):
        return max(np.min(np.abs(ev - p)) for p in pred)

    print(f"N={N:3d}  cond2(J)={sv[0] / sv[-1]:.4f}  sigma_min={sv[-1]:.4f}  sigma_max={sv[0]:.4f}  "
          f"min|eig J|={np.min(np.abs(eJ)):.4f}")
    print(f"        max over k<12 of dist(predicted (-1)^k(1-2P_2k(0)), eig J) = {match(eJ, pred_J):.1e};  "
          f"dist((1-2P_2k(0)), eig PJ) = {match(ePJ, pred_PJ):.1e};  dist((1-2P_2k(0)), eig J) = {match(eJ, pred_PJ):.2f}")
    print("        eigenvalues of J of largest modulus:", np.round(np.sort_complex(eJ[np.argsort(-np.abs(eJ))][:6]).real, 6))
