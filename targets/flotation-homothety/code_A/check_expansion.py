"""Check Phi_lam = Phi_0 + lam^2 Psi_2 + O(lam^4) on a non-elliptic symmetric body (Lemma 4 of constructor_A.md)."""
import numpy as np
from body import Body

a = np.zeros(9); b = np.zeros(9)
a[0] = 1.0; a[2] = 0.07; b[4] = 0.03; a[6] = 0.012; b[8] = -0.004
K = Body(a, b)
assert np.min(K.r(np.linspace(0, 2 * np.pi, 2000))) > 0
print("area", K.area())
for theta in [0.1, 0.7, 1.3, 2.2]:
    P0 = K.Phi0(theta); P2 = K.Psi2(theta)
    row = []
    for lam in [0.1, 0.05, 0.025, 0.0125]:
        P = K.Phi(theta, lam)
        row.append((lam, (P - P0) / lam ** 2, (P - P0 - lam ** 2 * P2) / lam ** 4))
    print(f"theta={theta:.2f} Phi0={P0:.12f} Psi2={P2:.10f}")
    for lam, q2, q4 in row:
        print(f"   lam={lam:<7} (Phi-Phi0)/lam^2={q2:.10f}  (Phi-Phi0-lam^2 Psi2)/lam^4={q4:.6f}")
