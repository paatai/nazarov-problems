# Curated by Paata Ivanisvili
# Remark (b): A=(2-y)^{2k}, x_j = eta cos(kappa j) (all of p_n and q_n).  Mean per n of H^{(4)} is eta^4/64 * P(z,z,1/z,1/z),
# P = multilinear symbol (coefficient of c_1..c_4).  Claim of the text: 4^{2k-6} eta^4 kappa^4 to leading order (k>=3).
# Prediction derived in the audit: edge at -2 moves out by delta = kappa^2 eta^2/32, contribution A(-2) delta^2/4 = 4^{2k-6} kappa^4 eta^4.
# Also: degree 3 (no resonant triples), degree 2: eta^2/4 * P2(z,1/z), and the edge shift itself from a periodic matrix.
from check3_symbol_orders import *

mp.dps = 60
for k in (1, 2, 3, 4, 5):
    A = poly_from_roots_pow([2, -1], 2 * k)
    row = []
    for kap in ("0.2", "0.1", "0.05", "0.025", "0.0125"):
        z = mpm.expj(mpf(kap))
        P4 = symbol_line(A, [z, z, 1 / z, 1 / z])
        row.append(mpm.nstr(mpm.re(P4) / 64 / mpf(kap) ** 4 / mpf(4) ** (2 * k - 6), 8))
    print("k=%d: H^(4)/(4^{2k-6} eta^4 kappa^4) for kappa=0.2,...,0.0125:" % k, " ".join(row))

# edge shift at -2 for x_j = eta cos(kappa j): smallest eigenvalue of the periodic matrix (period P sites, 2 kappa P = 2 pi)
import numpy as np
print("lowest edge E_- of the periodic matrix: (-2-E_-)/(kappa^2 eta^2/32)")
for P in (20, 40, 80):
    kap = np.pi / P
    for eta in (0.02, 0.01):
        n = np.arange(P)
        q = eta * np.cos(kap * (2 * n + 1))
        p = 1 + eta * np.cos(kap * 2 * n) / 2   # p_n couples n-1 and n
        J = np.zeros((P, P), dtype=np.longdouble)
        for i in range(P):
            J[i, i] += q[i]
            s = -1 if (i == 0 and P % 2) else 1
            J[i, i - 1] += p[i] * s
            J[i - 1, i] += p[i] * s
        E = np.linalg.eigvalsh(J.astype(float))
        print("   P=%d kappa=%.4f eta=%g: %.6f" % (P, kap, eta, (-2 - E[0]) / (kap ** 2 * eta ** 2 / 32)))
