"""Structure of the optimal multipliers in qjunction_socp.py.

Prints, for the optimal G_lo, G_hi: the coefficient moduli in windows of k, the values
G(-1), the partial sums P_n = sum_{k<=n} (-1)^k Ghat(k) (these govern the own-coset moments for
the alternating targets), and the relative errors R*m - u along the zone as a function of the
rank distance to the junction.
Usage: PYTHONPATH=/tmp/pylib python3 qjunction_profile.py r Kf kind
"""
import sys
import numpy as np
from qjunction_socp import solve

r = int(sys.argv[1]); Kf = float(sys.argv[2]); kind = sys.argv[3]
o = solve(r, Kf, kind)
x, y = o['x'], o['y']
K = len(x) - 1
print(f"r={r} K={K} kind={kind} rho0={o['rho0']:.4f}")
alt = (-1.0) ** np.arange(K + 1)
for name, c in (('G_lo', x), ('G_hi', y)):
    P = np.cumsum(alt * c)
    print(f"{name}: G(-1) = {np.sum(alt * c):.4f}, Ghat(0) = {c[0]:.4f}")
    edges = [0, 1, 2, 4, r // 4, r // 2, 3 * r // 4, r - 2, r + 2, 5 * r // 4, 3 * r // 2, 2 * r, 3 * r, K + 1]
    edges = sorted(set(e for e in edges if 0 <= e <= K + 1))
    for a, b in zip(edges[:-1], edges[1:]):
        print(f"   k in [{a},{b}): l2 = {np.linalg.norm(c[a:b]):.4f}, max|c| = {np.abs(c[a:b]).max():.4f}, "
              f"P_n at n={b-1}: {P[b-1]:.4f}")
R, lam, zone, coset, u, mom = o['R'], o['lam'], o['zone'], o['coset'], o['u'], o['mom']
rel = R * mom * np.conj(u)          # = 1 for exact interpolation
print("relative moments R*m/u on the zone (rank distance d to the junction rank r):")
for i in np.where(zone)[0]:
    d = int(R[i] - r)
    if abs(d + 0.5) < 4.5 or d in (-r // 2, -r // 4, r // 4, r // 2, r - 1):
        print(f"   d={d:+d} coset={int(coset[i])} R m / u = {rel[i].real:+.4f}{rel[i].imag:+.4f}i")
