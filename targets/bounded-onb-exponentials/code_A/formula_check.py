"""Check Lemma 5.3 (explicit formula for Geronimus phi_n) against the Szegő recursion, and Lemma 5.4/5.5 bounds."""
import numpy as np
from geronimus_check import phis, weight

worst = 0.0
for delta in [1e-3, 0.05, 0.3, 1.0, 1.7, 2.09]:
    beta = 1.5 * delta; a = np.cos(beta / 2); rho = np.sin(beta / 2)
    th = np.pi + np.linspace(-0.999 * beta, 0.999 * beta, 1001)
    P = phis(np.exp(1j * th), a, 60)
    kap = np.arccos(np.cos(th / 2) / rho)
    for n in range(60):
        F = np.exp(1j * n * th / 2) * (np.cos(n * kap) + a / np.tan(kap) * np.sin(n * kap)
                                        + 1j * (1 - a) * np.sin(th / 2) / (rho * np.sin(kap)) * np.sin(n * kap))
        worst = max(worst, np.max(np.abs(F - P[n])) / max(1, np.max(np.abs(P[n]))))
    # bound of Lemma 5.4 on the middle third
    thm = np.pi + np.linspace(-delta / 2, delta / 2, 401)
    Pm = phis(np.exp(1j * thm), a, 2000)
    W_I = delta / (2 * np.pi) * weight(thm, a)
    print(f"delta={delta}: max|phi_n| (n<2000) on middle third = {np.abs(Pm).max():.4f} (bound 1.528); "
          f"min W on I = {W_I.min():.4f} (bound 0.2339)")
print("max relative discrepancy formula vs recursion:", worst)
