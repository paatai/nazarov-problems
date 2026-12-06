"""E4: build the extremal configuration of Theorem B2 directly and check
(i) the maximizing window is the intended one, (ii) dPsi/dt approaches c* ~ 1.1219.
Left end: x = u_{i-1} = 1, A = u_i = 2.  Middle: plateau at level 2 (no internal dissipation).
Right end: B = u_j, z = u_{j+1}, w = u_{j+2} just below the admissibility threshold
2w^2 - 2w <= 1 + z - 2z^2, followed by the minimal continuation p_{m+1} = z + 2 P_m."""
import numpy as np
from e2_psi_check import psi_max, dpsi

phi = lambda p: p * (p - 1.0)
zs = np.linspace(0, 1, 200001)
Rz = zs * (1 + np.sqrt(3 + 2 * zs - 4 * zs ** 2)) / 4 - zs ** 2
z = zs[np.argmax(Rz)]
print("optimal z=%.5f  C_R=%.6f  c*=%.6f" % (z, Rz.max(), 1 + Rz.max()))
for eps in [1e-2, 1e-3, 1e-4, 1e-6]:
    B = (1 + np.sqrt(1 + 8 * z)) / 4 + 1e-9
    wthr = (1 + np.sqrt(3 + 2 * z - 4 * z ** 2)) / 2
    w = wthr - eps
    tail = [z, w]
    P = phi(z) + phi(w)
    while True:
        q = z + 2 * P
        if q <= 0:
            break
        tail.append(q); P += phi(q)
        if len(tail) > 400:
            break
    left = [0.0, 0.0, 1.0]            # u_{i-1} = 1 preceded by zeros (phi<=0 keeps window from extending)
    middle = [2.0] * 6 + [1.5, 1.2]
    u = np.array(left + middle + [B] + tail + [0.0] * 5)
    s = 0.0
    Pm, i, j = psi_max(u, s, len(u) - 3)
    d = dpsi(u, s, i, j)
    print("eps=%.0e  window [%d,%d] (intended [3,%d])  Psi=%.4f  dPsi=%.6f  tail len %d" %
          (eps, i, j, 3 + len(middle), Pm, d, len(tail)))
    # remove the internal dissipation by using a flat plateau 2,...,2 then B: report bound pieces
    xx, A = u[i - 1], u[i]
    Lv = 2 * xx * xx * A - xx * xx - 0.5 * A * A
    zz, ww, BB = u[j + 1], u[j + 2], u[j]
    Rv = -2 * BB * BB * zz + 0.5 * BB * BB + BB * zz - 0.5 * (BB * BB - zz * ww)
    diss = np.sum((u[i:j] - u[i + 1:j + 1]) ** 2)
    print("      L=%.6f R=%.6f diss/2=%.6f  L+R-diss/2=%.6f" % (Lv, Rv, diss / 2, Lv + Rv - diss / 2))
