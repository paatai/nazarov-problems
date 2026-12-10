# Hostile auditor H -- evidence only. Small arithmetic and quadrature checks of numbers quoted in constructor_H.md.
import numpy as np
from scipy.special import exp1

print(f"E1(0.27) = {exp1(0.27):.6f} (quoted 0.98493...)")
w = 25.0
eb2 = (2 * w - 1.005) ** 2 / (2.01 * w) / w
print(f"Prop 3.3(a): (2w-1.005)^2/(2.01 w) / w at w=25: {eb2:.5f} (quoted >= 1.910, increasing in w); minus 0.25 -> {eb2-0.25:.5f} (quoted 1.66)")
wp = 2.0 / 3.0
print(f"Prop 3.6: (2w'-1.005)^2/(2.01 w') at w'=2/3: {(2*wp-1.005)**2/(2.01*wp):.5f} (quoted 0.08044); 0.04044*0.984 = {0.04044*0.984:.5f}; "
      f"0.0396*(1-e^-1) = {0.0396*(1-np.exp(-1)):.5f}; 1+log(25*100) = {1+np.log(2500):.3f} <= 10")
print(f"(3/2)(1-e^-1) = {1.5*(1-np.exp(-1)):.4f} (quoted >= 0.948)")

# Example 3.7: q = 8 log(gamma)/gamma, r_c = (2(1-q))^{-1/2}, rho2 = q theta on B_rc, theta*eta off B_rc; theta = 1.
h = 2e-5
r = (np.arange(int(3.0 / h)) + 0.5) * h
for gamma in [1e2, 1e3, 1e4]:
    q = 8 * np.log(gamma) / gamma
    rc = (2 * (1 - q)) ** -0.5
    for eta_out, lab in [(1.0, "eta=1_B1"), (2.0, "eta=1_B2")]:
        rho2 = np.where(r <= rc, q, np.where(r <= eta_out, 1.0, 0.0))
        A = np.cumsum(rho2 * r) * h
        phi = -gamma * np.cumsum(A / r) * h
        wgt = np.exp(phi) * r
        Z = wgt.sum()
        Erho2 = (wgt * rho2).sum() / Z
        pB = wgt[r < 0.5].sum() / Z
        print(f"Ex 3.7, gamma={gamma:g}, {lab}: q={q:.4f}, r_c={rc:.4f}, eaten mass/(pi/2)={2*rc**2*(1-q):.4f}; "
              f"int rho2 dpi = {Erho2:.4f} vs 3q = {3*q:.4f}; pi(B_1/2) = {pB:.3f} (>= 1/2)")
