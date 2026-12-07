"""Class (Mix+) at one boundary gap: log-concave pieces with (LC) bounds + monotone pieces
(nondecreasing density on (alpha, b), bound delta * mass, [BN (4.6)-(4.7)]).
mu ∝ density p on (lo, hi); gap (lo, b).  Prints LP values with and without monotone pieces."""
import argparse, pickle
import numpy as np
from scipy import integrate
from gaplp import GapLP, cell_masses_density, exp_piece_masses, phi_kappa
from colgen import run

ap = argparse.ArgumentParser()
ap.add_argument("--case", default="abs")
ap.add_argument("--delta", type=float, default=0.5)
ap.add_argument("--m", type=float, default=1.0)  # kappa = -1/m for V-cases; for 'kmodel' kappa = +1/m
ap.add_argument("--b", type=float, default=1.0)
ap.add_argument("--L", type=float, default=200.0)
ap.add_argument("--R", type=float, default=200.0)
ap.add_argument("--iters", type=int, default=30)
ap.add_argument("--mono", type=int, default=1)
ap.add_argument("--NL", type=int, default=50)
ap.add_argument("--NR", type=int, default=40)
args = ap.parse_args()
m, delta, b = args.m, args.delta, args.b

if args.case == "abs":  # V = 1 + |x| on (-L, R)
    kappa = -1.0 / m
    lo, hi = -args.L, args.R
    p = lambda x: (1.0 + np.abs(x)) ** (-(m + 1))
    pts = sorted(set([lo, 0.0, b, hi]))
elif args.case == "ce2":
    kappa = -1.0 / m
    lo, hi, b = -args.L, 10.0, 0.01
    p = lambda x: np.where(x <= 0, 1.0 - x, 1.0 + 0.01 * x) ** (-(m + 1))
    pts = sorted(set([lo, 0.0, b, hi]))
elif args.case == "kmodel":  # kappa = 1/m model on (0, m): density (1 - x/m)^(m-1)
    kappa = 1.0 / m
    lo, hi = 0.0, m
    p = lambda x: np.clip(1.0 - x / m, 0, None) ** (m - 1)
    pts = [lo, b, hi]
elif args.case == "kbump":  # kappa = 1/m measure with interior mode: density (1 - |x|/m)^(m-1) on (-m, m)
    kappa = 1.0 / m
    lo, hi = -m, m
    p = lambda x: np.clip(1.0 - np.abs(x) / m, 0, None) ** (m - 1)
    pts = sorted(set([lo, 0.0, b, hi]))
else:
    raise SystemExit("case?")

Z = sum(integrate.quad(p, pts[k], pts[k + 1], limit=200)[0] for k in range(len(pts) - 1))
Gb = sum(integrate.quad(p, pts[k], pts[k + 1], limit=200)[0] for k in range(len(pts) - 1) if pts[k] >= b) / Z
target = phi_kappa(Gb, kappa, delta)
print(f"case={args.case} m={m} kappa={kappa:.4g} b={b} delta={delta}: G(b)={Gb:.10f} target={target:.10f} "
      f"G^delta={Gb ** delta:.10f} 1-delta*mu(J)={1 - delta * (1 - Gb):.10f}", flush=True)

# grid
if lo < -20:
    left = np.concatenate([-np.geomspace(1.0, -lo, args.NL // 2)[::-1], np.linspace(-1.0, min(0.0, b), args.NL // 2)])
else:
    left = np.linspace(lo, b, args.NL + 1)
if hi > 20:
    right = np.concatenate([np.linspace(b, b + 1.0, args.NR // 2), b + np.geomspace(1.0, hi - b, args.NR // 2)])
else:
    right = np.linspace(b, hi, args.NR + 1)
edges = np.unique(np.round(np.concatenate([left, np.linspace(min(0, b), b, 11), right, [lo, hi]]), 12))
edges = edges[(edges >= lo) & (edges <= hi)]
kb = int(np.argmin(np.abs(edges - b)))
assert abs(edges[kb] - b) < 1e-9, (edges[kb], b)
lp = GapLP(edges, cell_masses_density(p, edges), kb, delta)
print("  cells", len(edges) - 1, "discretized G", lp.G, flush=True)
slopes = np.concatenate([-np.geomspace(1e-2, 30, 10)[::-1], [0.0], np.geomspace(1e-2, 30, 10)])
for i in range(0, kb, 2):
    for j in range(kb + 1, len(edges), 2):
        for a in slopes:
            lp.add(exp_piece_masses(edges, i, j, a), ('exp', i, j, float(a)))
if args.mono:
    w = np.diff(edges)
    for i in range(kb):
        v = np.zeros(len(edges) - 1)
        v[i:kb] = w[i:kb]
        v /= v.sum()
        lp.cols.append(v)
        lp.vals.append(1 - delta)
        lp.params.append(('mono', i))
val, hist = run(lp, n_iter=args.iters, n_add=300, n_samples=20000, verbose=False)
print(f"  LP (mono={args.mono}) = {val:.10f}   margin vs target = {val - target:+.3e}", flush=True)
pickle.dump(dict(edges=edges, w=lp.w, params=lp.params, vals=lp.vals, y=lp.y, mu=lp.mu, target=target),
            open(f"/tmp/m3_{args.case}_{m}_{b}_{delta}_{args.mono}.pkl", "wb"))
