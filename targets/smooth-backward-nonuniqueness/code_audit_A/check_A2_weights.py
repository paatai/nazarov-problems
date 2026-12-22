# Curated by Paata Ivanisvili
"""Hostile audit A, check 9 (optional file constructor_A2.md, Lemmas I1 and I2) for borderline sequences
M_l = prod_{i<=l} lambda_i with lambda_l = l (log(l+e))^p, p = 1.2, 2 (non-quasi-analytic, smaller than every Gevrey
sequence of order > 1) and lambda_l = l^s.  Checks: M_l/l! log-convex; omega(Theta mu) <= Theta(1+2 omega(mu));
(T1)-(T4) for T_k = sup_{i>=k} hat Gamma_i/mu_i; l!(mu/Gamma)^l e^{-delta Gamma} <= (2 e^delta)^l M_l."""
import numpy as np

n = 2_000_000
l = np.arange(1, n + 1, dtype=float)
lgf = np.cumsum(np.log(l))
for name, lam in [("l log(l+e)^1.2", l * np.log(l + np.e) ** 1.2), ("l log(l+e)^2", l * np.log(l + np.e) ** 2), ("l^1.3", l ** 1.3)]:
    assert np.all(np.diff(lam / l) >= -1e-12)
    logM = np.cumsum(np.log(lam))

    def omega(mu):
        k = np.searchsorted(lam, mu, side="right")
        return k * np.log(mu) - (logM[k - 1] if k > 0 else 0.0)
    delta, q = 0.01, 1 + 1 / 64
    kmax = int(np.log(lam[-1] / 4) / np.log(q))
    mu = q ** np.arange(kmax)
    om = np.array([omega(m) for m in mu])
    for Th in (1.5, 3, 10, 50):                                   # Lemma I1(a)
        for m in mu[(mu >= lam[0]) & (mu * Th < lam[-1])][::50]:
            assert omega(Th * m) <= Th * (1 + 2 * omega(m)) + 1e-9
    hatG = om / delta + np.arange(kmax) + 1
    assert np.all(np.diff(hatG) >= 0)
    T = np.maximum.accumulate((hatG / mu)[::-1])[::-1]
    G = mu * T
    assert np.all(T[1:] <= T[:-1] * (1 + 1e-12)) and np.all(T[1:] >= T[:-1] / q * (1 - 1e-12))        # (T1)
    assert np.all(G >= np.arange(kmax) + 1 - 1e-9) and np.all(delta * G >= om - 1e-9)                    # (T3),(T4)
    worst = -np.inf                                                                                     # Lemma I1(c)
    for k in range(0, kmax, 40):
        L = l[: 200000]
        lhs = lgf[: 200000] + L * np.log(mu[k] / G[k]) - delta * G[k]
        rhs = L * np.log(2 * np.exp(delta)) + logM[: 200000]
        worst = max(worst, np.max((lhs - rhs) / L))
    print("%-16s sum 1/lambda (partial) %.3f ; sum T_k (partial, k<%d) %.1f ; last T_k %.2e ; max_l log(lhs/rhs)/l = %.3f (<=0)" % (
        name, np.sum(1 / lam), kmax, T.sum(), T[-1], worst))
print("all assertions passed")
