"""Check (evidence only): multipliers of D Phi_lam(1), D E_lam(1), D G_lam(1); E_lam = (Phi_lam - Phi_0)/lam^2;
lower bounds m_k >= 16 lam^2/pi^2 (k = 2 mod 4, k >= 6) and m_k >= sqrt3/2 - 1/3 (k = 0 mod 4) on a grid."""
import numpy as np
from nb import Body, m_k, ip

th = np.linspace(0.1, 3.0, 7)
eps = 1e-5
print("1. D Phi_lam(1)[cos k t] = m_k cos k t ; D G_lam(1)[cos k t] = (i^k-1)(m_k-1-i^k)/lam^2 cos k t")
for lam in [0.2, 0.05, 0.01]:
    for k in [4, 6, 8, 10, 14]:
        Bp, Bm = Body({k: (eps, 0.0)}), Body({k: (-eps, 0.0)})
        dPhi = (Bp.Phi(lam, th) - Bm.Phi(lam, th)) / (2 * eps)
        err1 = np.max(np.abs(dPhi - m_k(lam, k) * np.cos(k * th)))
        dG = (Bp.G(lam, th) - Bm.G(lam, th)) / (2 * eps)
        pred = (ip(k) - 1) * (m_k(lam, k) - 1 - ip(k)) / lam ** 2 * np.cos(k * th)
        err2 = np.max(np.abs(dG - pred))
        print(f"lam={lam:5.3f} k={k:3d} m_k={m_k(lam,k): .6e} m_k/lam^2={m_k(lam,k)/lam**2: .5f} "
              f"|dPhi-pred|={err1:.1e}  DG mult={(ip(k)-1)*(m_k(lam,k)-1-ip(k))/lam**2: .5f} |dG-pred|={err2:.1e}")

print("\n2. E_lam (direct) vs (Phi_lam - Phi_0)/lam^2 for a non-elliptic body")
B = Body({4: (0.002, 0.001), 6: (0.003, -0.001), 8: (0.001, 0.0), 10: (0.0, 0.0005)})
for lam in [0.2, 0.1, 0.05]:
    Ed = B.E(lam, th)
    Ef = (B.Phi(lam, th) - B.Phi0(th)) / lam ** 2
    print(f"lam={lam}: max|E_direct - E_fd| = {np.max(np.abs(Ed - Ef)):.2e}   (E ~ {np.max(np.abs(Ed)):.4f})")

print("\n3. grid check of the multiplier lower bounds, lam in (0, 1/2], 2 <= k <= 4000")
lams = np.concatenate([np.geomspace(1e-4, 0.5, 4000)])
worst2, worst0 = np.inf, np.inf
for k in range(2, 4001, 2):
    mk = m_k(lams, k)
    if k % 4 == 2 and k >= 6:
        worst2 = min(worst2, np.min(mk / (16 * lams ** 2 / np.pi ** 2)))
    if k % 4 == 0:
        worst0 = min(worst0, np.min(mk / (np.sqrt(3) / 2 - 1 / 3)))
print(f"min over grid of m_k / (16 lam^2/pi^2) for k=2 mod 4, k>=6: {worst2:.4f}  (must be >= 1)")
print(f"min over grid of m_k / (sqrt3/2 - 1/3) for k=0 mod 4:       {worst0:.4f}  (must be >= 1)")
print(f"m_2 at lam=0.3: {m_k(0.3, 2):.2e}")
