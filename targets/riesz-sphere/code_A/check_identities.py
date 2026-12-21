"""Checks of the stereographic identities used in constructor_A.md (Lemmas 4, 5).  Evidence only.

(1) |Phi(xi) - Phi(eta)| = 2|xi - eta| / sqrt((1+|xi|^2)(1+|eta|^2)),  |Phi(xi) - N|^2 = 4/(1+|xi|^2).
(2) U(x) = 2^{s-1} |x - N|^{1-s} V(Psi x)                                   (Lemma 5(b)).
(3) dPhi_xi . R^s_2 nu(xi) = 2^{-1-s} ( |x-N|^{s+3} T(x) + U(x) |x-N|^{s+1} ((N.x)x - N) ),  x = Phi(xi)
    (exact form of Lemma 5(c)), and the inequality
    |R^s_2 nu(xi)| <= 2^{-s}( |x-N|^{s+1}|T(x)| + |x-N|^s U(x) ) <= 4 |R^s mu(x)|.
Run:  nice -n 10 python3 check_identities.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from sphere_fields import (NPOLE, Phi, Psi, dPhi, field_mu, potential_mu, field_nu, potential_nu)

rng = np.random.default_rng(20261221)


def vmf(c, kappa):
    c = np.asarray(c, float) / np.linalg.norm(c)
    return lambda y: np.exp(kappa * (y @ c - 1.0))


def two_bumps(y):
    c1 = np.array([0.3, -0.4, 0.866]); c1 /= np.linalg.norm(c1)
    c2 = np.array([-0.7, 0.2, -0.3]); c2 /= np.linalg.norm(c2)
    return np.exp(6.0 * (y @ c1 - 1.0)) + 0.5 * np.exp(3.0 * (y @ c2 - 1.0))


# (1) distance identity
xi = rng.normal(size=(200, 2)) * 2.0
eta = rng.normal(size=(200, 2)) * 2.0
lhs = np.linalg.norm(Phi(xi) - Phi(eta), axis=1)
rhs = 2 * np.linalg.norm(xi - eta, axis=1) / np.sqrt((1 + np.sum(xi**2, 1)) * (1 + np.sum(eta**2, 1)))
e1 = np.max(np.abs(lhs - rhs) / rhs)
e2 = np.max(np.abs(np.sum((Phi(xi) - NPOLE)**2, 1) - 4 / (1 + np.sum(xi**2, 1))))
print(f"(1) max rel. error of chordal identity {e1:.2e}; of |Phi-N|^2 identity {e2:.2e}")

dens = {"vMF(kappa=4, centre (1,1,1))": vmf([1, 1, 1], 4.0),
        "two bumps (one near N)": two_bumps}
for name, f in dens.items():
    for s in (1.25, 1.5, 1.75):
        worst2 = worst3 = 0.0
        ratios = []
        for k in range(6):
            x = rng.normal(size=3); x /= np.linalg.norm(x)
            if x[2] > 0.97:
                continue
            xi0 = Psi(x)[0]
            U = potential_mu(x, f, s, nu=220, nphi=256)
            V = potential_nu(xi0, f, s, nu=220, nphi=256)
            worst2 = max(worst2, abs(U - 2**(s - 1) * np.linalg.norm(x - NPOLE)**(1 - s) * V) / U)
            R = field_mu(x, f, s, nu=220, nphi=256)
            T = R - (R @ x) * x
            Fn = field_nu(xi0, f, s, nu=220, nphi=256)
            J = dPhi(xi0)
            dN = np.linalg.norm(x - NPOLE)
            pred = 2**(-1 - s) * (dN**(s + 3) * T + U * dN**(s + 1) * ((NPOLE @ x) * x - NPOLE))
            worst3 = max(worst3, np.linalg.norm(J @ Fn - pred) / np.linalg.norm(pred))
            mid = 2**(-s) * (dN**(s + 1) * np.linalg.norm(T) + dN**s * U)
            ratios.append((np.linalg.norm(Fn) / mid, np.linalg.norm(Fn) / np.linalg.norm(R),
                           abs(R @ x + U / 2) / U))
        r = np.array(ratios)
        print(f"{name:32s} s={s}: (2) rel.err {worst2:.1e}  (3) rel.err {worst3:.1e}  "
              f"max|F|/mid = {r[:,0].max():.4f} (<=1)  max|F|/|R mu| = {r[:,1].max():.4f} (<=4)  "
              f"normal-component identity err {r[:,2].max():.1e}")
