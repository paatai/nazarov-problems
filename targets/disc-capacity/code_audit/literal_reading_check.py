"""Literal reading of P026-Q2 (u subharmonic on C, compactly supported Riesz measure,
arbitrary entire harmonic part allowed) is trivially false.  Evidence only.

mu = 0, u_N = -A Re p_N - A err_N with p_N the degree-N Taylor polynomial of
(b+z)/(b-z), |b| > 1.  On the closed disc  -A h_b - 2 A err_N <= u_N <= -A h_b,
h_b(z) = (|b|^2-|z|^2)/|b-z|^2, and {h_b >= lam} is the closed disc with centre
lam b/(1+lam) and radius |b|/(1+lam).  With lam1 = delta/A:
  A_delta  contains  {h_b >= lam1} ∩ D,  contained in {h_b >= lam1 - 2 err_N},
  A_{c delta}  contained in  {h_b >= c lam1 - 2 err_N}.
The inner disc of {h_b >= lam} ∩ D has radius (1 - lam t)/(1+lam) (b = 1+t).
"""
import numpy as np

rng = np.random.default_rng(1)
bad = 0
for _ in range(20000):
    b = (1 + rng.uniform(1e-4, 0.5)) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    lam = rng.uniform(0.01, 1e3)
    z = rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
    if abs(z) > 1:
        continue
    h = (abs(b) ** 2 - abs(z) ** 2) / abs(b - z) ** 2
    inside = abs(z - lam * b / (1 + lam)) <= abs(b) / (1 + lam)
    if (h >= lam) != inside and abs(h - lam) > 1e-9 * lam:
        bad += 1
print("Apollonius-disc description of {h_b >= lam}: mismatches =", bad, flush=True)

delta, c, eps = 1.0, 0.5, 0.1
print("delta = %.1f, c = %.2f, eps = %.2f, mass mu(C) = 0" % (delta, c, eps))
print("   lam1        t     N   err_N    capE<=     capE>=   ratio cap A_cd/(cap E)^(c+eps) <=")
for lam1 in [1e1, 1e2, 1e3, 1e4]:
    t = 1e-3 / lam1
    b = 1 + t
    N = int(np.ceil(np.log(1e6 * 2 / (b - 1)) / np.log(b)))
    err = 2 * b ** (-N) / (b - 1)
    if N <= 10 ** 6:
        zz = np.exp(1j * np.linspace(0, 2 * np.pi, 7, endpoint=False))
        exact = ((b + zz) / (b - zz)).real
        k = np.arange(1, N + 1)
        taylor = np.array([1 + 2 * np.sum((z0 / b) ** k).real for z0 in zz])
        assert np.max(np.abs(exact - taylor)) <= err * 1.0001 + 1e-6
    cap_up = (1 + t) / (1 + lam1 - 2 * err)
    cap_lo = (1 - lam1 * t) / (1 + lam1)
    num = (1 + t) / (1 + c * lam1 - 2 * err)
    print("%7.0e %8.1e %6d %7.1e %9.3e %9.3e   %.4f" % (lam1, t, N, err, cap_up, cap_lo, num / cap_lo ** (c + eps)))
print("ratio -> 0 like lam1^(c+eps-1)/c: no spreading beyond the trivial factor 1/c.")
