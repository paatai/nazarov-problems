"""Evidence only for R5.

(1) Norm identity ||F_J||^2 = int |f_0|^2 prod_j (1 + a_j^2/2) and orthogonality of the increments
    D_j = F_{j-1} a_j cos(2 pi k_j t + phi_j) for J <= 3 (trapezoid rule on a long interval; the integrands are
    band-limited and decay like t^-4, so the uniform-grid rule is very accurate).
(2) Pointwise behaviour of partial products at random points for many levels (k_j up to ~1e9).

sinc(x) = sin(pi x)/(pi x); sinc(W t) has spectrum in [-W/2, W/2], so sinc(W_0 t)^2 lies in PW_{W_0}.
"""
import numpy as np

W0 = 0.5
Ws = [0.5 * 2.0 ** (-j) for j in range(1, 40)]
Wp = W0 + sum(Ws)  # W' = sum_{j>=0} W_j  (= 1)
b = [1.5, 0.9, 0.6, 0.4, 0.3, 0.2, 0.15, 0.1, 0.08, 0.06, 0.05, 0.04]
shift = [0.3, -2.1, 5.0, 1.7, -0.4, 3.3, 0.0, 2.2, -1.1, 0.7, 0.5, -0.9]
phis = [0.4, 1.3, -0.7, 2.2, 0.1, -1.9, 0.8, 2.9, -0.3, 1.1, 0.6, -2.4]


def ks_S1(n, first=4.5):
    ks = [first]
    while len(ks) < n:
        r = sum(ks)
        ks.append(4.0 * (r + Wp) + 0.5)
    return ks


def f0(t):
    return np.sinc(W0 * t) ** 2


def a(j, t):  # j >= 1
    return b[j - 1] * np.sinc(Ws[j - 1] * (t - shift[j - 1]))


def norm_check():
    ks = ks_S1(3)
    print("k_1..k_3 =", ks, " (S1) with W'=", Wp)
    L, dt = 600.0, 1.0 / 1500.0
    t = np.arange(-L, L + dt / 2, dt)
    F = f0(t)
    pieces = [F.copy()]
    weight = np.abs(F) ** 2
    for j in range(1, 4):
        u = a(j, t) * np.cos(2 * np.pi * ks[j - 1] * t + phis[j - 1])
        D = F * u
        pieces.append(D)
        F = F + D
        weight = weight * (1 + a(j, t) ** 2 / 2)
        lhs = np.trapezoid(np.abs(F) ** 2, t)
        rhs = np.trapezoid(weight, t)
        print(f"J={j}: ||F_J||^2 = {lhs:.10f}   int|f0|^2 prod(1+a^2/2) = {rhs:.10f}   diff = {lhs - rhs:.2e}")
    G = np.array([[np.trapezoid(p * q, t) for q in pieces] for p in pieces])
    off = G - np.diag(np.diag(G))
    print("Gram matrix of f0, D_1, D_2, D_3: diag =", np.round(np.diag(G), 8), " max |off-diag| =", f"{np.abs(off).max():.2e}")


def pointwise_products(nlev=12, npts=6, seed=7):
    rng = np.random.default_rng(seed)
    ks = ks_S1(nlev)
    ts = rng.uniform(-20, 20, size=npts)
    print(f"partial products P_J(t) = prod_(j<=J) (1 + a_j(t) cos(2 pi k_j t + phi_j)), k_{nlev} = {ks[-1]:.3e}")
    for t in ts:
        P, row = 1.0, []
        for j in range(1, nlev + 1):
            P *= 1 + a(j, t) * np.cos(2 * np.pi * ks[j - 1] * t + phis[j - 1])
            row.append(P)
        print(f"  t={t:+.4f}: " + " ".join(f"{x:.5f}" for x in row[-6:]))


if __name__ == "__main__":
    norm_check()
    pointwise_products()
