"""Evidence for Lemma 4.1 (m = 2): eigenvalues of the covariance of (F, dF/du1, dF/du2) at the points of an n x n grid of spacing D
in T_L, for the cube and the ball cutoffs. F(u) = D^{-1/2} sum_{k in Lambda_L} zeta_k e^{ik.u/L}, so the covariance of a family of
derivatives at points is Re(Phi Phi^*)/#Lambda_L with Phi[(j,alpha),k] = (ik/L)^alpha e^{ik.x_j/L}.
Usage: python3 quadform_check.py > out.txt   (numpy; run with nice -n 10 and at most 2 BLAS threads).
"""
import itertools
import sys

import numpy as np


def lattice(L, cutoff):
    r = int(np.floor(L))
    ks = np.array([(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1)], dtype=float)
    if cutoff == "ball":
        ks = ks[(ks ** 2).sum(axis=1) <= L * L + 1e-9]
    return ks


def covariance(L, cutoff, pts, with_grad=True):
    ks = lattice(L, cutoff)
    phase = np.exp(1j * pts @ ks.T / L)
    rows = [phase]
    if with_grad:
        rows.append(phase * (1j * ks[:, 0] / L)[None, :])
        rows.append(phase * (1j * ks[:, 1] / L)[None, :])
    Phi = np.vstack(rows)
    C = (Phi @ Phi.conj().T).real / len(ks)
    return (C + C.T) / 2


def grid(n, D):
    return np.array(list(itertools.product(range(n), repeat=2)), dtype=float) * D


def main():
    out = sys.stdout
    out.write("Lemma 4.1(ii): lambda_min of Cov(F, grad F) at n x n grid points of spacing D\n")
    out.write("cutoff   L    n   D    lambda_min    lambda_max\n")
    for cutoff in ("cube", "ball"):
        for L in (8, 16, 32):
            for n in (4, 6):
                for D in (1.0, 2.0, 3.0, 4.0, 6.0):
                    if n * D >= 2 * np.pi * L:
                        continue
                    ev = np.linalg.eigvalsh(covariance(L, cutoff, grid(n, D)))
                    out.write(f"{cutoff:5s} {L:4d} {n:4d} {D:4.1f} {ev[0]:12.4e} {ev[-1]:12.4e}\n")
    out.write("\nLemma 4.1(ii), larger spacings, L = 32: lambda_min should stabilise in n once D >= D_Q\n")
    out.write("cutoff   n    D    lambda_min\n")
    for cutoff in ("cube", "ball"):
        for D in (6.0, 8.0, 10.0, 12.0, 16.0):
            for n in (4, 6, 8, 10):
                if n * D >= 2 * np.pi * 32:
                    continue
                ev = np.linalg.eigvalsh(covariance(32, cutoff, grid(n, D)))
                out.write(f"{cutoff:5s} {n:4d} {D:5.1f} {ev[0]:12.4e}\n")
    out.write("\nCube, D = 12, L = 32, larger n (does lambda_min level off?)\n")
    for n in (12, 14, 16):
        ev = np.linalg.eigvalsh(covariance(32, "cube", grid(n, 12.0)))
        out.write(f"cube  {n:4d}  12.0 {ev[0]:12.4e}\n")
    out.write("\nLemma 4.1(i): lambda_max of Cov(F) at n x n grid points of spacing 1 (bounded in n despite the slow decay)\n")
    out.write("cutoff   L    n    lambda_max\n")
    for cutoff in ("cube", "ball"):
        for L in (16, 32):
            for n in (4, 8, 12, 16):
                ev = np.linalg.eigvalsh(covariance(L, cutoff, grid(n, 1.0), with_grad=False))
                out.write(f"{cutoff:5s} {L:4d} {n:4d} {ev[-1]:12.4e}\n")


if __name__ == "__main__":
    main()
