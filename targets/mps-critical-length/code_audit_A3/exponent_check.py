# Curated by Paata Ivanisvili
"""Corollary 8: evaluation of the constant (2.9) with W=2+pi/(rho gamma), W'=2+pi T/rho, gamma=1, A=cot(pi/(T+1)), rho=(T-1)/4; and the variant in
which |ghat(x)|<=B(rho|x|)^{-3/2} is used for l<=m-2 (third term 2 sqrt2 kappa^2 T^{1/2} B rho^{-3/2} gamma^{-1}/(A0 A)).  Monotonicity in A.
Also: A=cot(pi/(T+1)) against smallest eigenvalues of Gram matrices of 1-separated sets, and the quotient in (2.4) with more digits."""
import numpy as np
from dual_check import B0, BB, ghat

K = 2 + 2 ** .5


def c(T, rho, A, g):
    A0 = B0 / np.sqrt(rho * A); W = 2 + np.pi / (rho * g); W1 = 2 + np.pi * T / rho; base = K / np.sqrt(T * A) / A0 + 8 * K * BB * np.sqrt(W * W1) / (A0 * A)
    C = base + 8 / 3 ** .5 * K ** 2 * T ** .5 * BB / rho ** 2 / g ** 1.5 / (A0 * A), base + 2 * 2 ** .5 * K ** 2 * T ** .5 * BB / rho ** 1.5 / g / (A0 * A)
    return [min(1, 1 / (2 * x)) / (2 * np.e * A0) for x in C]


if __name__ == '__main__':
    for s in (1, .3, .1, 1e-2, 1e-3, 1e-4, 1e-5):
        x = c(1 + s, s / 4, 1 / np.tan(np.pi / (2 + s)), 1.)
        print("T-1=%g: c=%.3e, c/(T-1)^3=%.3e;  variant c=%.3e, c/(T-1)^2.5=%.3e" % (s, x[0], x[0] / s ** 3, x[1], x[1] / s ** 2.5))
    for T, rho in ((1, .05), (2, .3)):
        print("T=%g rho=%g: c increasing in A: %s" % (T, rho, bool(np.all(np.diff([c(T, rho, A, np.sqrt(6 * A) / np.pi / T ** 1.5)[0] for A in np.logspace(-6, np.log10(T), 80)]) > 0))))
    rng = np.random.default_rng(0)
    for T in (1.05, 1.2, 1.6):
        Tp = (1 + T) / 2; worst = 9
        for tr in range(60):
            lam = np.r_[0, np.cumsum(1 + (rng.random(119) < rng.random()) * rng.random(119) * rng.choice([.1, .5, 1.]))] if tr >= 3 else np.r_[np.arange(60), np.arange(60) + 60 + [.5, .3, 0][tr]]
            worst = min(worst, np.linalg.eigvalsh(Tp * np.sinc(Tp * (lam[:, None] - lam[None, :])))[0])
        print("T=%.2f: smallest eigenvalue found %.4f >= cot(pi/(T+1)) = %.4f" % (T, worst, 1 / np.tan(np.pi / (T + 1))))
    # (2.4): ||sum b_j psi_j||^2 = int |Q^#|^2 dy (Plancherel), Gram matrix of psi_j computed on the frequency side
    for name, pat, T, rho in (("gaps 1,1,1,3/2", [1, 1, 1, 1.5], 1, .04), ("clusters", [.3, .3, 2.6, 1.7], 1, .05), ("integers, T=1.2", [1.], 1.2, .05)):
        N = 80; ls = np.r_[0, np.cumsum(np.resize(pat, N - 1))]; ls -= ls.mean(); Lp = T - 2 * rho; G = Lp * np.sinc(Lp * (ls[:, None] - ls[None, :])); A = np.linalg.eigvalsh(G)[0]
        y = np.arange(-2 ** 13, 2 ** 13) / T; psh = (Lp * np.sinc(Lp * (y[:, None] - ls[None, :])) @ np.linalg.inv(G)) * ghat(rho * (y[:, None] - ls[None, :]))
        print("(2.4) %s: quotient %.6f" % (name, np.sqrt(np.linalg.eigvalsh(psh.T @ psh / T)[-1] * A)))
