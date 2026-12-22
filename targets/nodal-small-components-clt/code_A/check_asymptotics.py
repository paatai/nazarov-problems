# Curated by Paata Ivanisvili
"""Lemma 3.3: compare t_{kl} (Wigner small-d matrix, computed from the generator) with varpi_{k-l};
prints max over |k|,|l| <= K of |t_kl - varpi_{k-l}| D^{3/2}/K^2 for many angles, including angles near the antipode."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import eval_legendre
for n in (60, 200):
    k = np.arange(-n, n + 1); nu = np.sqrt(n * (n + 1.0))
    al = np.sqrt((n + k[1:]) * (n - k[1:] + 1.0))            # alpha_{k}, k=-n+1..n
    # L_e = -(i/2)(alpha_{k+1} E_{k+1} + alpha_k E_{k-1}):  i L_e is real symmetric tridiagonal with entries alpha/2
    ev, V = eigh_tridiagonal(np.zeros(2 * n + 1), al / 2)
    ev = np.round(ev)
    worst = 0
    for th in np.concatenate([np.linspace(0.05, 3.09, 60), np.pi - np.linspace(0.05, 0.3, 10)]):
        # rotation about e by angle th in the basis E_k: candidates for the matrix t (up to phases i^{k-l})
        # we need the rotation about e_perp; conjugating by diag(i^k) turns L_e into L_{e_perp}
        U = (V * np.exp(-1j * th * ev)) @ V.T
        ph = 1j ** (k % 4)
        for s in (1, -1):
            t = (ph[:, None] ** s) * U * (np.conj(ph)[None, :] ** s)
            l0 = eval_legendre(n, np.cos(th)); l1 = np.sin(th) / nu * n * (eval_legendre(n - 1, np.cos(th)) - np.cos(th) * eval_legendre(n, np.cos(th))) / np.sin(th) ** 2
            if abs(t[n + 1, n] - l1) < 1e-9 and abs(t[n, n] - l0) < 1e-9: break
        else:
            raise SystemExit('sign convention not matched')
        assert abs(t.imag).max() < 1e-9
        t = t.real; D = nu * np.sin(th)
        w = lambda m: l0 * np.cos(m * np.pi / 2) + l1 * np.sin(m * np.pi / 2)
        for K in (1, 2, 3, 5, 7):
            if K * K <= D / 4:
                idx = np.arange(-K, K + 1)
                diff = max(abs(t[n + a, n + b] - w(a - b)) for a in idx for b in idx)
                worst = max(worst, diff * D ** 1.5 / K ** 2)
    print(n, 'max |t-varpi| D^{3/2}/K^2 =', worst)
