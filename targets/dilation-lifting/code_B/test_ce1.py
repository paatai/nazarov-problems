"""Audit counterexample 1 (truncated): m = 1, V = max(1, 1-x) on (-L, R), b = 0.
Compare: gamma mixture, phi_kappa(G), and the gap LP with a dictionary of exponential/kinked pieces."""
import sys
import numpy as np
from scipy import integrate
from gaplp import GapLP, cell_masses_density, exp_piece_masses, kink_piece_masses, phi_kappa

L = float(sys.argv[1]) if len(sys.argv) > 1 else 1000.0
R = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
delta = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
m = 1.0
kappa = -1.0 / m

V = lambda x: np.maximum(1.0, 1.0 - x)
p = lambda x: V(x) ** (-(m + 1))
Zmu = L / (1 + L) + R
G = R / Zmu
target = phi_kappa(G, kappa, delta)


def gamma_value():
    f = lambda s: np.exp(-s) * (1 - np.exp(-s * L) + R * s) * (R * s / (1 - np.exp(-s * L) + R * s)) ** delta
    v, _ = integrate.quad(f, 0, np.inf, limit=400)
    return v / Zmu


print(f"L={L} R={R} delta={delta}: G={G:.10f} target phi={target:.10f} gamma={gamma_value():.10f}")
print(f"  trivial upper bound 1 - delta*mu(J) (monotone density) = {1 - delta * (1 - G):.10f}")

# grid
NL, NR = 70, 40
left = -np.geomspace(1e-3, L, NL)[::-1]
edges = np.concatenate([left, [0.0], np.linspace(0, R, NR + 1)[1:]])
edges[0] = -L
kb = NL  # index of cell starting at 0
mu_c = cell_masses_density(p, edges)
lp = GapLP(edges, mu_c, kb, delta)
print("  discretized G =", lp.G)
ne = len(edges)
slopes = np.concatenate([-np.geomspace(1e-3, 50, 25)[::-1], [0.0], np.geomspace(1e-3, 50, 25)])
# single-slope pieces straddling b
for i in range(0, kb, 2):
    for j in range(kb + 1, ne, 2):
        for a in slopes:
            lp.add(exp_piece_masses(edges, i, j, a))
val = lp.solve()
print(f"  LP single-slope dictionary: {val:.10f}  ({len(lp.vals)} cols)")
# kinked pieces with kink at b: slope a1 on left, a2 <= a1 on right
for it in range(6):
    best = []
    for i in range(0, kb, 2):
        for j in range(kb + 1, ne, 2):
            for a1 in slopes[::2]:
                for a2 in slopes[::2]:
                    if a2 > a1:
                        continue
                    ms = kink_piece_masses(edges, i, kb, j, a1, a2)
                    rc = lp.reduced_cost(ms)
                    if rc > 1e-9:
                        best.append((rc, i, j, a1, a2))
    best.sort(reverse=True)
    for rc, i, j, a1, a2 in best[:400]:
        lp.add(kink_piece_masses(edges, i, kb, j, a1, a2))
    val = lp.solve()
    print(f"  LP + kinked (iter {it}): {val:.10f}  ({len(lp.vals)} cols, {len(best)} improving)")
    if not best:
        break
print("  margin LP - target =", val - target)
np.save("/tmp/ce1_y.npy", lp.y)
