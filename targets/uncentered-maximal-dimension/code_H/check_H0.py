"""Evidence only. (1) Lemma H0 with exact quadrature: E U_n = n E log(1 + V/n), V ~ Unif[-alpha, beta], against -lambda*sigma.
(2) Convergence in h of the potential identity P_phi(c1) - P_phi(c2) = int_{c1}^{c2} (T phi - phi) for a fixed staircase."""
import numpy as np


def EU_exact(lam, n):
    sig = 1.0 / (2 + lam)
    a, b = (1 + lam) * sig, (1 - lam) * sig
    # closed form: int_{-a}^{b} n log(1 + v/n) dv / (a + b), with F(v) = n[(n + v) log(1 + v/n) - v]
    F = lambda v: n * ((n + v) * np.log1p(v / n) - v)
    return (F(b) - F(-a)) / (a + b)


for lam in [0.05, 0.2, 1 / 3, 0.5, 0.8, 0.99]:
    sig = 1 / (2 + lam)
    vals = [EU_exact(lam, n) + lam * sig for n in [1, 2, 5, 20, 200, 2000, 10 ** 5]]
    print(f"lam={lam:.3f}: E U_n + lam*sigma for n=1,2,5,20,200,2000,1e5 = " + ", ".join(f"{v:.3e}" for v in vals)
          + ("   (all < 0: OK)" if max(vals) < 0 else "   VIOLATION"))

# identity check at several h, uniform window (n = inf), lam = 0.5, theta = 0.1, a fixed staircase
lam, theta = 0.5, 0.1
sig = 1 / (2 + lam)
a, b = (1 + lam) * sig, (1 - lam) * sig
steps = [(0.0, 1.0), (0.37, 0.8), (0.9, 0.55), (1.6, 0.3), (2.3, 0.12), (3.1, 0.05), (4.0, 0.0)]


def psi_of(y):
    out = np.ones_like(y)
    for pos, val in steps:
        out[y >= pos] = val
    return out


for h in [0.004, 0.002, 0.001, 0.0005]:
    y = np.arange(0, 8, h) + h / 2  # midpoints
    ka, kb = int(round(a / h)), int(round(b / h))
    # use exact window endpoints a, b only through grids that divide them approximately; report the error
    u = (np.arange(-ka, kb) + 0.5) * h
    w = np.ones_like(u) / len(u)
    phi = np.clip(psi_of(y), theta, 1) - theta
    pad = np.concatenate([np.full(ka, 1 - theta), phi, np.zeros(kb)])
    Tphi = np.convolve(pad, w[::-1], mode="valid")[: len(y)]
    A_eff, B_eff = ka * h, kb * h

    def P(c):
        xs = (np.arange(int(A_eff / h)) + 0.5) * h
        left = np.sum(np.clip((A_eff - xs) / (A_eff + B_eff), 0, 1) * (np.clip(psi_of(c - xs), theta, 1) - theta)) * h
        xs2 = (np.arange(int(B_eff / h)) + 0.5) * h
        right = np.sum(np.clip((B_eff - xs2) / (A_eff + B_eff), 0, 1) * (np.clip(psi_of(c + xs2), theta, 1) - theta)) * h
        return left - right

    c1, c2 = 0.2, 5.0
    i1, i2 = int(round(c1 / h)), int(round(c2 / h))
    lhs = P(c1) - P(c2)
    rhs = np.sum((Tphi - phi)[i1:i2]) * h
    print(f"h={h}: P(c1)-P(c2) = {lhs:.6f}, int(T phi - phi) = {rhs:.6f}, difference = {abs(lhs - rhs):.2e}")
