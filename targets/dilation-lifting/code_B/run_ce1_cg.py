"""Audit counterexample 1 (truncated), column generation with random kinked pieces."""
import sys
import numpy as np
from scipy import integrate
from gaplp import GapLP, cell_masses_density, exp_piece_masses, phi_kappa
from colgen import run

L = float(sys.argv[1]) if len(sys.argv) > 1 else 1000.0
R = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
delta = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
NL = int(sys.argv[4]) if len(sys.argv) > 4 else 60
NR = int(sys.argv[5]) if len(sys.argv) > 5 else 30
iters = int(sys.argv[6]) if len(sys.argv) > 6 else 40
m = 1.0
kappa = -1.0 / m
V = lambda x: np.maximum(1.0, 1.0 - x)
p = lambda x: V(x) ** (-(m + 1))
Zmu = L / (1 + L) + R
G = R / Zmu
target = phi_kappa(G, kappa, delta)
f = lambda s: np.exp(-s) * (1 - np.exp(-s * L) + R * s) * (R * s / (1 - np.exp(-s * L) + R * s)) ** delta
gam = integrate.quad(f, 0, np.inf, limit=400)[0] / Zmu
print(f"L={L} R={R} delta={delta} NL={NL} NR={NR}: G={G:.10f} target={target:.10f} gamma={gam:.10f} "
      f"monotone-bound={1 - delta * (1 - G):.10f}", flush=True)
left = -np.geomspace(1e-3, L, NL)[::-1]
edges = np.concatenate([left, [0.0], np.linspace(0, R, NR + 1)[1:]])
edges[0] = -L
kb = NL
lp = GapLP(edges, cell_masses_density(p, edges), kb, delta)
slopes = np.concatenate([-np.geomspace(1e-2, 30, 10)[::-1], [0.0], np.geomspace(1e-2, 30, 10)])
for i in range(0, kb, 3):
    for j in range(kb + 1, len(edges), 3):
        for a in slopes:
            lp.add(exp_piece_masses(edges, i, j, a), ('exp', i, j, float(a)))
val, hist = run(lp, n_iter=iters, n_add=400, n_samples=30000)
print(f"final LP = {val:.10f}, target = {target:.10f}, margin = {val - target:.3e}")
import pickle
pickle.dump(dict(y=lp.y, edges=edges, mu=lp.mu, w=lp.w, params=lp.params, vals=lp.vals, G=lp.G), open(f"/tmp/ce1_cg_{L}_{R}_{delta}.pkl", "wb"))
