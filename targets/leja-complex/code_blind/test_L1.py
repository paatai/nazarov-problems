"""Checks: (i) DP for I_tau equals brute force; (ii) L1(a) identity with the exponents e_i; (iii) L1(b) inequality."""
import numpy as np
from itau import log_I_tau, brute_I_tau, R_n, e_exponents, lam_AN, kappa

rng = np.random.default_rng(1)
print("lambda =", lam_AN(), " kappa(1) =", kappa(1.0))

# (i) DP vs brute force
maxerr = 0.0
for trial in range(300):
    q = rng.integers(1, 11)
    y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
    tau = rng.uniform(0.2, 1.0)
    a = log_I_tau(y, tau)
    b = np.log(brute_I_tau(y, tau))
    maxerr = max(maxerr, abs(a - b))
print("(i) max |log I_DP - log I_brute| over 300 random configs:", maxerr)

# (ii) L1(a): R_n(y) = R_n(phi(y)) prod (|phi'(y0)|/|phi'(yi)|)^{e_i/2}, sum e_i = q-1, e_i>=0
maxerr = 0.0
for trial in range(2000):
    q = rng.integers(1, 12)
    y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
    a, b, c, d = rng.normal(size=4) + 1j * rng.normal(size=4)
    phi = lambda z: (a * z + b) / (c * z + d)
    dphi = lambda z: (a * d - b * c) / (c * z + d) ** 2
    inner = list(range(1, q))
    mask = rng.integers(0, 1 << max(q - 1, 0)) if q > 1 else 0
    nvec = [0] + [inner[i] for i in range(q - 1) if mask >> i & 1] + [q]
    e = e_exponents(q, nvec)
    assert e.min() >= 0 and e.sum() == q - 1
    lhs = np.log(R_n(y, nvec))
    rhs = np.log(R_n(phi(y), nvec)) + np.sum(e / 2 * (np.log(abs(dphi(y[0]))) - np.log(np.abs(dphi(y[1:])))))
    maxerr = max(maxerr, abs(lhs - rhs))
print("(ii) L1(a) identity, max abs log error over 2000 random (y, Mobius, n):", maxerr)

# (iii) L1(b): y on circle |z-c|=r, p on circle, phi(z) = i (p'+z')/(p'-z') with z'=(z-c)/r, p'=(p-c)/r maps circle to R
worst = -np.inf
worst_anti = -np.inf
for trial in range(2000):
    q = rng.integers(1, 12)
    c0 = rng.normal() + 1j * rng.normal()
    r = rng.uniform(0.3, 3)
    th = rng.uniform(0, 2 * np.pi, size=q + 1)
    y = c0 + r * np.exp(1j * th)
    tau = rng.uniform(0.3, 1.0)
    for anti in (False, True):
        tp = th[0] + np.pi if anti else rng.uniform(0, 2 * np.pi)
        p = c0 + r * np.exp(1j * tp)
        phi = lambda z: 1j * ((p - c0) / r + (z - c0) / r) / ((p - c0) / r - (z - c0) / r)
        t = phi(y)
        assert np.max(np.abs(t.imag)) < 1e-6 * (1 + np.max(np.abs(t)))
        lhs = log_I_tau(y, tau)
        rhs = (q - 1) * np.log(2 * r / abs(y[0] - p)) + log_I_tau(t.real.astype(complex), tau)
        if anti:
            worst_anti = max(worst_anti, lhs - rhs)
        else:
            worst = max(worst, lhs - rhs)
print("(iii) L1(b) max of log I(y) - log RHS (should be <= 0): generic p:", worst, " antipodal p:", worst_anti)
