"""General runner: mu ∝ V^{-(m+1)} on (lo, hi), V convex piecewise linear; boundary gap (lo, b).
Prints gamma-mixture value, target phi_kappa(G(b)), and column-generation LP value."""
import sys, pickle, argparse
import numpy as np
from scipy import integrate
from gaplp import GapLP, cell_masses_density, exp_piece_masses, phi_kappa
from colgen import run

ap = argparse.ArgumentParser()
ap.add_argument("--case", default="ce2")
ap.add_argument("--L", type=float, default=1000.0)
ap.add_argument("--delta", type=float, default=0.01)
ap.add_argument("--m", type=float, default=1.0)
ap.add_argument("--iters", type=int, default=40)
ap.add_argument("--NL", type=int, default=60)
ap.add_argument("--NR", type=int, default=40)
args = ap.parse_args()
m, delta, L = args.m, args.delta, args.L
kappa = -1.0 / m

if args.case == "ce2":  # audit counterexample 2 (truncated at -L)
    lo, hi, b = -L, 10.0, 0.01
    V = lambda x: np.where(x <= 0, 1.0 - x, 1.0 + 0.01 * x)
    kinks = [0.0]
elif args.case == "ce1":
    lo, hi, b = -L, 5.0, 0.0
    V = lambda x: np.maximum(1.0, 1.0 - x)
    kinks = [0.0]
elif args.case == "model":  # Lomax truncated far right: V = 1 + x/m on (0, L)
    lo, hi, b = 0.0, L, 2.0
    V = lambda x: 1.0 + x / m
    kinks = []
else:
    raise SystemExit("unknown case")

p = lambda x: V(x) ** (-(m + 1))
pts = sorted(set([lo, hi, b] + kinks))
Zmu = sum(integrate.quad(p, pts[k], pts[k + 1], limit=200)[0] for k in range(len(pts) - 1))
Gb = sum(integrate.quad(p, pts[k], pts[k + 1], limit=200)[0] for k in range(len(pts) - 1) if pts[k] >= b) / Zmu
target = phi_kappa(Gb, kappa, delta)


def gamma_value():
    def Gs(s):
        num = sum(integrate.quad(lambda x: np.exp(-s * (V(x) - 1)), pts[k], pts[k + 1], limit=200)[0]
                  for k in range(len(pts) - 1) if pts[k] >= b)
        den = sum(integrate.quad(lambda x: np.exp(-s * (V(x) - 1)), pts[k], pts[k + 1], limit=200)[0]
                  for k in range(len(pts) - 1))
        return num / den, den
    # pi(ds) ∝ s^m Z(s) ds, Z(s) = e^{-s} den(s)
    def integrand(t):  # s = t/(1-t)
        s = t / (1 - t)
        g, den = Gs(s)
        return s ** m * np.exp(-s) * den * g ** delta / (1 - t) ** 2
    from math import gamma
    v = integrate.quad(integrand, 0, 1, limit=200, epsabs=1e-12)[0]
    return v / (gamma(m + 1) * Zmu)


print(f"case={args.case} L={L} m={m} delta={delta}: G(b)={Gb:.10f} target={target:.10f} gamma={gamma_value():.10f}",
      flush=True)
# grid: geometric far left (if lo very negative), fine around b and kinks
if args.case == "model":
    edges = np.unique(np.concatenate([np.linspace(0, b, args.NL + 1), b + np.geomspace(1e-3, L - b, args.NR)]))
    kb = args.NL
else:
    left = -np.geomspace(1e-3, -lo, args.NL)[::-1]
    mid = np.linspace(0, b, 6) if b > 0 else np.array([0.0])
    right = np.linspace(b, hi, args.NR + 1)
    edges = np.unique(np.concatenate([left, [0.0], mid, right]))
    edges[0] = lo
    kb = int(np.searchsorted(edges, b))
assert abs(edges[kb] - b) < 1e-12
lp = GapLP(edges, cell_masses_density(p, edges), kb, delta)
print("  discretized G:", lp.G, " cells:", len(edges) - 1, flush=True)
slopes = np.concatenate([-np.geomspace(1e-2, 30, 10)[::-1], [0.0], np.geomspace(1e-2, 30, 10)])
for i in range(0, kb, 3):
    for j in range(kb + 1, len(edges), 3):
        for a in slopes:
            lp.add(exp_piece_masses(edges, i, j, a), ('exp', i, j, float(a)))
val, hist = run(lp, n_iter=args.iters, n_add=400, n_samples=30000)
print(f"final LP = {val:.10f}, target = {target:.10f}, margin = {val - target:.3e}")
pickle.dump(dict(y=lp.y, edges=edges, mu=lp.mu, w=lp.w, params=lp.params, vals=lp.vals, G=lp.G, target=target),
            open(f"/tmp/cg_{args.case}_{L}_{m}_{delta}.pkl", "wb"))
