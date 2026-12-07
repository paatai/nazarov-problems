"""(1) Check the exact formula P1 at random points.  (2) Check quadrature convergence of I_lambda."""
import numpy as np
from common import D, frac_coeffs_rational, I_lambda_rational, I_lambda_irrational

rng = np.random.default_rng(1)
e = lambda x: np.exp(2j * np.pi * x)

print("P1 check: max |S_direct - S_formula| over random t")
for (p, q, lam) in [(1, 2, 7), (3, 7, 20), (5, 13, 50), (21, 34, 100), (7, 30, 61), (-5, 12, 33), (89, 144, 300)]:
    t = rng.random(25)
    a = frac_coeffs_rational(p % q, q, lam)
    S_direct = np.array([(a * e(np.arange(lam + 1) * tt)).sum() for tt in t])
    S_form = (q - 1) / (2 * q) * D(lam, t)
    for k in range(1, q):
        S_form = S_form + D(lam, t - p * k / q) / (q * (e(k / q) - 1))
    print(f"  p={p:4d} q={q:4d} lam={lam:4d}: {np.abs(S_direct - S_form).max():.2e}")

print("\nQuadrature convergence (oversample 4, 8, 16, 32):")
for (p, q, lam) in [(610, 987, 986), (610, 987, 20000), (6765, 10946, 10945)]:
    vals = [I_lambda_rational(p, q, lam, os) for os in (4, 8, 16, 32)]
    print(f"  p/q={p}/{q} lam={lam}: " + "  ".join(f"{v:.7f}" for v in vals))
phi = (np.sqrt(5) - 1) / 2
for lam in (1000, 100000):
    vals = [I_lambda_irrational(phi, lam, os) for os in (4, 8, 16, 32)]
    print(f"  golden lam={lam}: " + "  ".join(f"{v:.7f}" for v in vals))
