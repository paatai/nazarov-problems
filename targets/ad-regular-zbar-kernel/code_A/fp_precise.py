"""F(p_0) for the four-corner set at the corner fixed point p_0 = 1+i, with the rigorous discretisation bound
|F - F_L| <= (3/4) * diam(cell hull at level L) * sup|grad K| on the other cells' hulls, |grad K(w)| <= 3/|w|^2, dist >= 1.5."""
import numpy as np
from ss_energy import points, KZ
vs = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]); rho = 0.25
ifs = [(rho + 0j, v * (1 - rho), False) for v in vs]
p0 = vs[0]
lines = []
for L in (6, 7, 8, 9):
    pts, w = points(ifs, L - 1, 0.0)
    F = sum(np.sum(rho * w * KZ(p0 - (a * pts + b))) for (a, b, r) in ifs[1:])
    err = 0.75 * (2 * np.sqrt(2) * rho**L) * 3 / 1.5**2
    lines.append("L=%d  F(p_0) = %.9f %+.9fi   |F| = %.9f   rigorous discretisation error <= %.2e" % (L, F.real, F.imag, abs(F), err))
# natural scale: field of one neighbouring cell at the corner
pts, w = points(ifs, 6, 0.0)
a, b, r = ifs[1]
one = np.sum(rho * w * KZ(p0 - (a * pts + b)))
lines.append("for scale: field at p_0 of the single neighbouring cell S_2(E): |.| = %.6f" % abs(one))
open('fp_precise.txt', 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
