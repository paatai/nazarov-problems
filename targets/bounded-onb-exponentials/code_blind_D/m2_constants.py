"""Blind reconstruction D: the decimal constants of the m = 2 proof (double precision, rounded outward by hand)."""
import numpy as np

a = lambda d: 2 / np.pi * (np.log(1 / np.tan(d / 4)) + d + np.sqrt(2 * d / np.sin(d / 2)))
F = lambda v: np.arcsin(v) - v * np.sqrt(1 - v * v)
bL = lambda L: (1 - L ** -2) ** -0.5
mm4 = lambda L: 2 / np.sqrt(np.pi * L) * (1 - L ** -2) ** 0.125
phi0 = np.arccos(1 / 3)

theta = 0.9
r = (1 - np.sqrt(1 - theta ** 2)) / theta
cr = (1 + r * r) / (1 - r * r)
A0 = 1 / (1 - r) + r / (3 * (1 - r) ** 2)
A1p = 1 / (1 - r) ** 2 + (1 + r) / (3 * (1 - r) ** 3)
K = max(A0, A0 + cr * A1p, A0 + 2 * cr * A1p, (3 * cr + 1) * A0 + 2 * cr * r * A1p)
print(f"(S) theta={theta} r={r:.6f} c_r={cr:.6f} A0<={A0:.6f} A1'<={A1p:.6f}")
print(f"    caseA={A0 + cr * A1p:.4f} caseB1={A0 + 2 * cr * A1p:.4f} caseB2={(3 * cr + 1) * A0 + 2 * cr * r * A1p:.4f}  K={K:.4f}")
print(f"    L=1.1: b_L={bL(1.1):.6f} (mM)^1/4={mm4(1.1):.6f}  B=b_L*K={bL(1.1) * K:.4f}  C_S={max(bL(1.1) ** 0.5, bL(1.1) * K * mm4(1.1)):.4f}")
print(f"    overlap: (S) D<=(0.9/0.55)(n+1)={0.9 / 0.55:.5f}(n+1), (P) D>=(n+2)/0.855={1 / 0.855:.5f}(n+2); n>={(2 / 0.855 - 0.9 / 0.55) / (0.9 / 0.55 - 1 / 0.855):.4f}")

v2 = 0.57
lmin = 1 - 20 / np.pi * F(v2)
print(f"(P) F(0.57)={F(v2):.6f}  lambda_min>=1-(20/pi)F={lmin:.6f}  sin(phi0-0.62)={np.sin(phi0 - 0.62):.6f}  a(0.62)={a(0.62):.6f}")
rl = bL(3) * (1 + 2.86)
KV = 2 * rl ** 2 / lmin
print(f"    |r_l|<={rl:.5f}  K_V<={KV:.3f}  sup ONB(V)<={np.sqrt(KV):.4f}  C_P={max(bL(3) ** 0.5, np.sqrt(KV) * mm4(3)):.4f}")
