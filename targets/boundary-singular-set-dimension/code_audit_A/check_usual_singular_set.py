# Curated by Paata Ivanisvili
# Illustration of Section 6 of the audit: a planar C^1 domain and a positive harmonic h with grad h = 0 on a large null set.
# Phi' = q = 3 + log(1+V) on the upper half-plane, V = sum_{k<=J} k^{-2} (3/2)^k (extension of the indicator of E_k), Re V > 0,
# E_k = k-th stage of the ternary Cantor set E. The total mass of V stays bounded, and V -> infinity on E as J -> infinity.
# arg q = tangent angle of the boundary curve Phi(R), |grad h| = 1/|q| at the boundary.
import numpy as np
def stages(J):
    I = [(0.0, 1.0)]; out = []
    for _ in range(J):
        I = [p for a, b in I for p in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]; out.append(I)
    return out
x = np.concatenate([np.linspace(-3, 4, 14001), np.linspace(0, 1, 40001)])
for J in (3, 5, 7, 9, 11):
    st = stages(J); z = x + 1j * 3.0**(-J) * 1e-2; V = np.zeros_like(z)
    for k, I in enumerate(st, 1):
        for a, b in I: V += 1.5**k / k**2 * (np.log(b - z) - np.log(a - z)) / (np.pi * 1j)
    q = 3 + np.log(1 + V); inE = np.zeros_like(x, bool)
    for a, b in st[-1]: inE |= (x > a) & (x < b)
    far = (x < -.5) | (x > 1.5)
    print('J=%2d  min Re V=%.1e  max|angle|=%.3f  on E_J: max|angle|=%.3f, max|grad h|=%.3f   away from E: |grad h|>=%.3f'
          % (J, V.real.min(), np.abs(np.angle(q)).max(), np.abs(np.angle(q[inE])).max(), (1 / np.abs(q[inE])).max(), (1 / np.abs(q[far])).min()), flush=True)
