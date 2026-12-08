"""Ring kernel for s = 1 in R^3 (shared by the audit-2 scripts)."""
import math

PI = math.pi


def ring_kernel(r, P, Z):
    """(E_rho, E_z) per unit mass-per-radian of a horizontal ring of radius r at height 0, for the field
    K(z) = z/|z|^2 at a point at horizontal distance P from the axis and relative height Z.
    Returns (0, 0) exactly on the ring (a null set for the quadratures that use it)."""
    if P == 0.0:
        return 0.0, -2 * PI * Z / (r * r + Z * Z)
    N = r * r - P * P + Z * Z
    Q = ((r - P) ** 2 + Z * Z) * ((r + P) ** 2 + Z * Z)
    if Q == 0.0:
        return 0.0, 0.0
    sq = math.sqrt(Q)
    if N >= 0:
        er = -4 * PI * P * Z * Z / (sq * (N + sq))
    else:
        er = PI / P * (N / sq - 1)
    return er, -2 * PI * Z / sq
