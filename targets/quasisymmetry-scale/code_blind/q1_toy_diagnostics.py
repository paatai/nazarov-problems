"""Diagnostics for q1_toy_mechanism.py: size of the integral term, path independence, and signs inside the half-strip."""
import numpy as np
from q1_toy_mechanism import K_and_P, gl_panels, g, n, rho

c = 2.0
delta = np.tan(c / (2.0 * n))


def parts(W, path):
    zeta = delta * W / rho
    xx = abs(zeta) ** 2 / (1 + abs(zeta) ** 2)
    if path == "straight":
        legs = [(0.0, W)]
    else:
        s = 1.0 if W.imag >= 0 else -1.0
        legs = [(0.0, 1j * s * np.pi / 2), (1j * s * np.pi / 2, W)]
    integral = 0j
    for a, b in legs:
        tau, wt = gl_panels(abs(b - a), nodes=40)
        w = a + tau * (b - a)
        K, _ = K_and_P(n, np.array([[xx]]), (w / W)[None, :])
        integral += np.sum(g(w) * K[0] * wt) * (b - a) / W
    _, P = K_and_P(n, np.array([[xx]]), np.zeros((1, 1)))
    return g(W), integral, P[0, 0]


print("c=%.1f, n=%d, A=50, rho=%.1f" % (c, n, rho))
print("point W            g(W)=Psi+1            integral term           P_n(cos th)   u")
for W in (-2.9 + 0j, -1.0 + 0.5j, -0.3 + 0.0j, 0.0 + 2.0j, 1.0 + 1.8j, 2.5 + 1.6j, 0.5 + 2.8j, -2.0 - 2.0j):
    gw, I, P = parts(W, "bent" if W.real > 0 else "straight")
    print("%-16s %-22s %-24s %.5f   %+.5f" % (W, np.round(gw, 6), np.round(I, 6), P, (gw + I).real - P))

print("\npath independence (straight vs bent) at points where both are numerically feasible:")
for W in (0.3 + 2.0j, 0.2 + 1.7j, 0.6 - 2.5j):
    a = parts(W, "straight")
    b = parts(W, "bent")
    print("   W=%s  straight=%s  bent=%s" % (W, np.round(a[0] + a[1], 10), np.round(b[0] + b[1], 10)))

print("\ninside the half-strip (Re W>0, |Im W|<=pi/2): u at sample points (bent path through i*pi/2 not needed: use straight)")
for W in (0.05 + 0j, 0.3 + 0.5j, 1.0 + 0.0j, 1.0 + 1.4j, 2.0 + 1.5j, 0.2 + 1.55j):
    gw, I, P = parts(W, "straight")
    print("   W=%-12s u=%+.4e" % (W, (gw + I).real - P))
