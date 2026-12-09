"""Hostile audit D: Proposition D5 (digit-alignment twist) -- exact checks; Lemma D3 / Theorem D4 constant arithmetic.

Phases k_j*phi mod 1 are computed with exact fractions; expectations by enumerating all sign patterns.
(a) eta_{k_j} = e(r_j), 0 <= r_j <= 1/(2(M-1));  max Rayleigh quotient of S^phi on U={sum c_j = 0} <= pi^2 d/(M-1)^2;
    #eigenvalues < 1/2 >= d-1 whenever M-1 > pi sqrt(2d).
(b) ||P_U eta||^2 <= pi^2 d/(M-1)^2 for EVERY omega.
(c) lambda_max >= (d-1)^2/d whenever d*pi/(M-1) <= 1.
(d) M_j = 2^{j+4}, k_j = M_1...M_j, single twist phi = sum_i beta_i/(M_1...M_i) (truncated at i <= d+3; the tail
    changes each r_j by < 2^-40): r_j <= 1/M_{j+1}, >= d-1 eigenvalues < 1/2, lambda_max >= (d-1)^2/d.
"""
import itertools
import math
from fractions import Fraction as Fr
import numpy as np


def phases_eta(ks, phi_terms, nsig):
    """ks: list of ints; phi(omega) = sum_i beta_i * w_i (w_i Fractions), beta_i = (1 - xi_i)/4.
    The sign of frequency k_j is xi_j (j < len(ks)).  Returns eta (patterns x d) and r (patterns x d)."""
    pats = list(itertools.product([1, -1], repeat=nsig))
    d = len(ks)
    eta = np.zeros((len(pats), d), complex)
    rr = np.zeros((len(pats), d))
    for a, xi in enumerate(pats):
        beta = [Fr(1 - x, 4) for x in xi]
        phi = sum(beta[i] * phi_terms[i] for i in range(len(phi_terms)))
        for j, k in enumerate(ks):
            ph = (k * phi) % 1
            r = (ph - beta[j]) % 1  # should be the small remainder r_j
            eta[a, j] = xi[j] * np.exp(2j * np.pi * float(ph))
            rr[a, j] = float(r)
    return eta, rr


print("(a)-(c): k_j = M^j, phi = sum_{i<=d} beta_i M^-i, X = Omega")
print(" M  d | max r_j*2(M-1) | maxRQ_U / (pi^2 d/(M-1)^2) | #eig<1/2 (>=d-1 if M-1>pi*sqrt(2d)) | lam_max vs (d-1)^2/d | (b) max_w ||P_U eta||^2 / bound")
for M in [4, 6, 8, 12, 16, 24]:
    for d in [2, 3, 5, 7, 9]:
        ks = [M ** j for j in range(1, d + 1)]
        w = [Fr(1, M ** i) for i in range(1, d + 1)]
        eta, rr = phases_eta(ks, w, d)
        G = (eta.T @ eta.conj()) / len(eta)  # G[j,l] = E eta_j conj(eta_l): <S c, c> = c^T G conj(c)... use Hermitian form
        H = G.conj()  # <S c,c> = sum c_j conj(c_l) E[eta_j conj(eta_l)] = c^H (G^T) c ; G^T = conj(G) since Hermitian
        H = 0.5 * (H + H.conj().T)
        ev = np.linalg.eigvalsh(H)
        Pu = np.eye(d) - np.ones((d, d)) / d
        rq = np.linalg.eigvalsh(Pu @ H @ Pu)[-1]
        bound = math.pi ** 2 * d / (M - 1) ** 2
        cond_a = (M - 1) > math.pi * math.sqrt(2 * d)
        cond_c = d * math.pi / (M - 1) <= 1
        pu_eta = np.sum(np.abs(eta - eta.mean(axis=1, keepdims=True)) ** 2, axis=1).max()
        assert rr.max() <= 1 / (2 * (M - 1)) + 1e-15 and rr.min() >= -1e-15
        assert rq <= bound * (1 + 1e-12)
        assert pu_eta <= bound * (1 + 1e-12)
        if cond_a:
            assert np.sum(ev < 0.5) >= d - 1
        if cond_c:
            assert ev[-1] >= (d - 1) ** 2 / d - 1e-12
        print(f"{M:2d} {d:2d} | {rr.max()*2*(M-1):.4f} | {rq/bound:.4f} | {np.sum(ev<0.5)} (cond {'Y' if cond_a else 'n'}) |"
              f" {ev[-1]:.3f} vs {(d-1)**2/d:.3f} (cond {'Y' if cond_c else 'n'}) | {pu_eta/bound:.4f}")

print("\n(d): M_j = 2^{j+4}, k_j = M_1...M_j, one twist for all d")
for d in [2, 3, 4, 5, 6, 7]:
    Ms = [2 ** (j + 4) for j in range(1, d + 4)]
    ks, prod = [], 1
    for j in range(d):
        prod *= Ms[j]
        ks.append(prod)
    w, prod = [], 1
    for i in range(d + 3):
        prod *= Ms[i]
        w.append(Fr(1, prod))
    eta, rr = phases_eta(ks, w, d + 3)
    G = (eta.T @ eta.conj()) / len(eta)
    H = 0.5 * (G.conj() + G.conj().conj().T)
    ev = np.linalg.eigvalsh(H)
    rbound = max(rr[:, j].max() * Ms[j + 1] for j in range(d))
    assert rbound <= 1 + 1e-12
    assert np.sum(ev < 0.5) >= d - 1 and ev[-1] >= (d - 1) ** 2 / d - 1e-12
    print(f"d={d}: max_j r_j*M_(j+1) = {rbound:.4f} (<=1); #eig<1/2 = {np.sum(ev<0.5)} (>= {d-1}); "
          f"lam_max = {ev[-1]:.4f} (>= {(d-1)**2/d:.4f})")

print("\nLemma D3 / Theorem D4 arithmetic")
Ns = np.arange(1, 10 ** 6 + 1)
R = np.ceil(16 * np.pi * Ns.astype(float) ** 2)
assert np.all(R <= 52 * Ns.astype(float) ** 2)
assert np.all(np.pi * (Ns - 1) * Ns / R <= 1 / 16 + 1e-15)  # Bernstein step: (1/(2R)) * 2 pi (N-1) d N <= d/16
print(f"R=ceil(16 pi N^2) <= 52 N^2 for N<=1e6: True;  22*52/3 = {22*52/3:.3f} <= 6 e^4.2 = {6*math.exp(4.2):.3f}")
print(f"(11/16)(p - 2R e^-c0 d) < p/2  <=>  e^(c0 d) < 22R/(3p): check (11/16-1/2)=3/16, (11/16)*2/(3/16) = {11/16*2/(3/16):.4f}")
L12 = math.log(12)
print(f"log 12 = {L12:.5f}; 1.7*log12 = {1.7*L12:.4f} >= 4.2; 1.21*log12 = {1.21*L12:.4f} >= 3; "
      f"log5 = {math.log(5):.4f} <= 0.65*log12 = {0.65*L12:.4f}; 1.65 <= 1.2*log4 = {1.2*math.log(4):.4f}")
k = 1 / 20
print(f"(1-k)^2 - (1+k^2)/2 = {(1-k)**2-(1+k**2)/2:.5f} >= 0.4")
print(f"D11: (1/8)(19/20)^2 = {(19/20)**2/8:.5f} > 1/10")
