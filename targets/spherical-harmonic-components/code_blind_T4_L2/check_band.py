"""Band facts for Y = p_n^{n/2}: zeros, first zero, slopes at zeros, F(pi/2), spacing, (S1)."""
import sys
import numpy as np
from legendre import p_and_dp, zeros, pnm

for n in [int(a) for a in sys.argv[1:]] or [1008]:
    m = n // 2
    om = np.sqrt(n + 0.5)
    sin_c = np.sqrt(m * m - 0.25) / (n + 0.5)
    thc = np.arcsin(sin_c)
    z = zeros(n, m, thc, np.pi / 2 - 1e-9, npts=40 * n)
    Q = lambda th: (n + 0.5) ** 2 - (m * m - 0.25) / np.sin(th) ** 2
    Qp = lambda th: 2 * (m * m - 0.25) * np.cos(th) / np.sin(th) ** 3
    tau1 = z[0]
    beta_star = np.pi ** -0.5 * (np.pi / 2 * (n * n - 1)) ** (1 / 3)
    rb = beta_star / (40 * np.sqrt(2) * n * n * om)
    p, dp = p_and_dp(n, m, z)
    # F at pi/2 (u = sqrt(sin) p; at pi/2 u = p, u' = p')
    p2, dp2 = p_and_dp(n, m, np.array([np.pi / 2]))
    F2 = p2[0] ** 2 + dp2[0] ** 2 / Q(np.pi / 2)
    print(f"n={n} m={m}: zeros in (theta_c, pi/2): {len(z)} (expected {m // 2 if (n - m) % 2 == 0 else (m - 1) // 2})")
    print(f"  theta_c={thc:.6f}  tau_1={tau1:.6f}  tau_1<=pi/4: {tau1 <= np.pi / 4}  tau_1-theta_c={tau1 - thc:.3e}"
          f"  pi/(2 sqrt Q(tau1))={np.pi / (2 * np.sqrt(Q(tau1))):.3e}")
    print(f"  Q(tau_1)={Q(tau1):.6e}  ((pi/2)(n^2-1))^(2/3)={(np.pi / 2 * (n * n - 1)) ** (2 / 3):.6e}"
          f"  Q^1.5/((pi/2)Q')={Q(tau1) ** 1.5 / (np.pi / 2 * Qp(tau1)):.4f}")
    print(f"  min|p'(tau_i)|={np.min(np.abs(dp)):.4f}  beta_*={beta_star:.4f}  ratio={np.min(np.abs(dp)) / beta_star:.4f}")
    print(f"  F(pi/2)={F2:.6f}  1/pi={1 / np.pi:.6f}  2/pi={2 / np.pi:.6f}")
    sp = np.diff(z)
    print(f"  min spacing={sp.min():.6e}  pi/(n+1/2)={np.pi / (n + 0.5):.6e}  r_b={rb:.4e}")
    print(f"  (2 sin tau_1)^n = {np.exp(n * np.log(2 * np.sin(tau1))):.6f} (need >= 1/4)")
    # max |p| over [0,pi] versus omega
    th = np.linspace(1e-3, np.pi / 2, 20000)
    pp, _ = p_and_dp(n, m, th)
    print(f"  max|p| on grid = {np.max(np.abs(pp)):.4f}  omega = {om:.4f}")
