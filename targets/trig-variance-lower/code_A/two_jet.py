"""2-jet constant of Lemma 4.1 (evidence only).

gamma_L = min_{|A|_F = 1} Var_{mu_L}(lambda^T A lambda), mu_L = uniform measure on Lambda_L / L,
Lambda_L = {k in Z^m : |k|_inf <= L} (cube) or {|k| <= L} (ball).
In the coordinates x = (A_aa ; sqrt(2) A_ab, a<b) one has |x| = |A|_F and
lambda^T A lambda = <x, psi(lambda)>, psi = (lambda_a^2 ; sqrt(2) lambda_a lambda_b), so gamma_L is the
smallest eigenvalue of Cov_{mu_L}(psi).
"""
import itertools
import sys

import numpy as np


def lattice(m, L, cutoff):
    r = np.arange(-L, L + 1)
    pts = np.array(list(itertools.product(r, repeat=m)), dtype=float)
    if cutoff == "ball":
        pts = pts[(pts ** 2).sum(1) <= L * L + 1e-9]
    return pts / L


def psi(lam):
    m = lam.shape[1]
    cols = [lam[:, a] ** 2 for a in range(m)]
    cols += [np.sqrt(2.0) * lam[:, a] * lam[:, b] for a in range(m) for b in range(a + 1, m)]
    return np.stack(cols, 1)


def gamma(m, L, cutoff):
    P = psi(lattice(m, L, cutoff))
    C = np.cov(P, rowvar=False, bias=True)
    return np.linalg.eigvalsh(C)[0]


if __name__ == "__main__":
    out = []
    for m, Ls, Linf in [(2, [2, 3, 4, 6, 8, 12, 16, 24, 32, 64], 400), (3, [2, 3, 4, 6, 8, 12, 16, 24], 80)]:
        for cutoff in ["cube", "ball"]:
            vals = [(L, gamma(m, L, cutoff)) for L in Ls]
            ginf = gamma(m, Linf, cutoff)
            line = f"m={m} {cutoff}: " + " ".join(f"L={L}:{g:.4f}" for L, g in vals) + f" | L={Linf} (proxy for limit): {ginf:.4f}"
            out.append(line)
            print(line)
            sys.stdout.flush()
