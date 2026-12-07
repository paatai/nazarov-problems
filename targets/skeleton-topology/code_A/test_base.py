import numpy as np
from lattice_model import Model, SP
m = Model()
# periodicity check
z = np.array([0.3+0.2j, -0.7+1.1j])
print("U periodic x:", m.U(z+SP)-m.U(z), " y:", m.U(z+1j*SP)-m.U(z))
# gradient check by finite differences
h=1e-6
for z0 in [0.31+0.27j, 1.1-0.4j]:
    gx=(m.U(z0+h)-m.U(z0-h))/(2*h); gy=(m.U(z0+1j*h)-m.U(z0-1j*h))/(2*h)
    print("grad fd", gx+1j*gy, "analytic", m.grad(z0))
cps = m.critical_points(2.0)
for c in cps: print(np.round(c[0]/SP,4), c[1], np.round(abs(c[2]),4))
