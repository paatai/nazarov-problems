"""Cutting-plane LP for (Mix+)/(Mix) at one boundary gap, with the complete pricing of Prop. 2.4:
after each LP solve, the dual f = y + 1_[b,hi) is checked against ALL log-affine segment pieces (grid in (s,t,a) plus
local refinement); violated pieces are added as columns.  At the end the script reports
    upper bound  U = int f dmu + max(0, -min slack)   (valid upper bound on Phi+ if the (s,t,a)-search is exhaustive),
    lower value  L = LP value (a feasible cellwise decomposition; evidence only, cell relaxation).
Usage: python3 certify.py --case kmodel --m 2 --b 1 --delta 0.5 --mono 1 --rounds 12"""
import argparse, pickle
import numpy as np
from scipy import integrate
from scipy.optimize import minimize
from gaplp import GapLP, cell_masses_density, exp_piece_masses, phi_kappa

ap = argparse.ArgumentParser()
ap.add_argument("--case", default="kmodel")
ap.add_argument("--delta", type=float, default=0.5)
ap.add_argument("--m", type=float, default=2.0)
ap.add_argument("--b", type=float, default=1.0)
ap.add_argument("--L", type=float, default=1000.0)
ap.add_argument("--R", type=float, default=10.0)
ap.add_argument("--mono", type=int, default=1)
ap.add_argument("--rounds", type=int, default=12)
ap.add_argument("--N", type=int, default=90)
ap.add_argument("--amax", type=float, default=3000.0)
ap.add_argument("--nadd", type=int, default=400)
ap.add_argument("--eps", type=float, default=1.0)
ap.add_argument("--V", default="1,-2,1,0.5")  # case pl: c1,s1,c2,s2,... for V = max_k (c_k + s_k x)
args = ap.parse_args()
m, delta, b = args.m, args.delta, args.b

if args.case == "kmodel":  # kappa = 1/m model on (0, m)
    kappa = 1.0 / m
    lo, hi = 0.0, m
    p = lambda x: np.clip(1.0 - x / m, 0, None) ** (m - 1)
    n_left = int(args.N * b / hi)
    edges = np.unique(np.concatenate([np.linspace(lo, b, n_left + 1), np.linspace(b, hi, args.N - n_left + 1)]))
elif args.case in ("ce2", "ce1"):
    kappa = -1.0 / m
    lo = -args.L
    if args.case == "ce2":
        hi, b = 10.0, 0.01
        p = lambda x: np.where(x <= 0, 1.0 - x, 1.0 + 0.01 * x) ** (-(m + 1))
    else:
        hi, b = args.R, 0.0
        p = lambda x: np.where(x <= 0, 1.0 - x, 1.0) ** (-(m + 1))
    left = np.concatenate([-np.geomspace(1.0, -lo, 30)[::-1], np.linspace(-1.0, min(0.0, b), 21)])
    right = np.concatenate([np.linspace(b, b + 1.0, 21), b + np.geomspace(1.0, hi - b, 15)])
    edges = np.unique(np.round(np.concatenate([left, np.linspace(min(0, b), b, 6), right, [lo, hi]]), 12))
elif args.case == "vee":  # V = max(1 - eps x, 1 + x/m): heavy left tail, kappa-model on the right; mode 0 < b
    kappa = -1.0 / m
    eps = args.eps
    lo, hi = -args.L, args.R
    p = lambda x: np.maximum(1.0 - eps * x, 1.0 + x / m) ** (-(m + 1))
    left = np.concatenate([-np.geomspace(1.0, -lo, 30)[::-1], np.linspace(-1.0, 0.0, 21)])
    right = np.concatenate([np.linspace(b, b + 1.0, 21), b + np.geomspace(1.0, hi - b, 20)])
    edges = np.unique(np.round(np.concatenate([left, np.linspace(0, b, 16), right, [lo, hi]]), 12))
elif args.case == "pl":  # V = max_k (c_k + s_k x) convex piecewise linear, p = V^{-(m+1)}: kappa = -1/m concave
    kappa = -1.0 / m
    lo, hi = -args.L, args.R
    pairs = np.array([float(z) for z in args.V.split(",")]).reshape(-1, 2)
    p = lambda x: np.max(np.stack([c + s * np.asarray(x) for c, s in pairs]), axis=0) ** (-(m + 1))
    bps = []
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            if pairs[i, 1] != pairs[j, 1]:
                bps.append((pairs[j, 0] - pairs[i, 0]) / (pairs[i, 1] - pairs[j, 1]))
    bps = [z for z in bps if lo < z < hi]
    left = np.concatenate([-np.geomspace(1.0, -lo, 30)[::-1], np.linspace(-1.0, min(0.0, b), 21)])
    right = np.concatenate([np.linspace(b, b + 1.0, 21), b + np.geomspace(1.0, hi - b, 20)])
    edges = np.unique(np.round(np.concatenate([left, np.linspace(min(0, b), b, 16), right, bps, [lo, hi]]), 12))
else:
    raise SystemExit("case?")
edges = edges[(edges >= lo) & (edges <= hi)]
kb = int(np.argmin(np.abs(edges - b)))
assert abs(edges[kb] - b) < 1e-9
N = len(edges) - 1
mu_cells = cell_masses_density(p, edges)
mu_cells /= mu_cells.sum()
G = mu_cells[kb:].sum()
target = phi_kappa(G, kappa, delta)
print(f"case={args.case} m={m} kappa={kappa:.4g} b={b} delta={delta} cells={N}: G={G:.10f} target={target:.10f} "
      f"G^delta={G ** delta:.10f} 1-delta*mu(J)={1 - delta * (1 - G):.10f}", flush=True)

lp = GapLP(edges, mu_cells, kb, delta)
slopes = np.concatenate([-np.geomspace(1e-2, 30, 8)[::-1], [0.0], np.geomspace(1e-2, 30, 8)]) * 2.0 / (hi - lo) \
    if hi - lo < 50 else np.concatenate([-np.geomspace(1e-3, 30, 8)[::-1], [0.0], np.geomspace(1e-3, 30, 8)])
for i in range(0, kb, 3):
    for j in range(kb + 1, N + 1, 3):
        for a in slopes:
            lp.add(exp_piece_masses(edges, i, j, a), ('exp', i, j, float(a)))
if args.mono:
    w = np.diff(edges)
    for i in range(kb):
        v = np.zeros(N)
        v[i:kb] = w[i:kb]
        v /= v.sum()
        lp.cols.append(v)
        lp.vals.append(1 - delta)
        lp.params.append(('mono', i))


def Fcdf(x, s, t, a):
    x = np.clip(x, s, t)
    if a > 0:
        return 1.0 - np.expm1(a * (x - t)) / np.expm1(a * (s - t))
    if a < 0:
        return np.expm1(a * (x - s)) / np.expm1(a * (t - s))
    return (x - s) / (t - s)


def piece_masses(s, t, a):
    return np.diff(Fcdf(edges, np.asarray(s)[..., None], np.asarray(t)[..., None], a), axis=-1)


def slack_grid(f, S, T, a):
    masses = piece_masses(S, T, a)
    Gp = masses[..., kb:].sum(axis=-1)
    return masses @ f - np.clip(Gp, 0, 1) ** delta, masses


s_grid = np.unique(np.concatenate([lo + (b - lo) * np.linspace(0, 1, 70, endpoint=False),
                                   b - (b - lo) * np.geomspace(1e-6, 1, 50), edges[:kb]]))
s_grid = s_grid[(s_grid >= lo) & (s_grid < b)]
t_grid = np.unique(np.concatenate([b + (hi - b) * np.linspace(0, 1, 71)[1:], b + (hi - b) * np.geomspace(1e-6, 1, 50),
                                   edges[kb + 1:]]))
t_grid = t_grid[(t_grid > b) & (t_grid <= hi)]
a_grid = np.concatenate([-np.geomspace(1e-3, args.amax, 60)[::-1], [0.0], np.geomspace(1e-3, args.amax, 60)])
a_grid = a_grid * 2.0 / min(hi - lo, 2.0e3)
S, T = np.meshgrid(s_grid, t_grid, indexing="ij")


def search(f, n_keep):
    found = []
    for a in a_grid:
        sl, masses = slack_grid(f, S, T, a)
        flat = sl.ravel()
        idx = np.argpartition(flat, min(8, flat.size - 1))[:8]
        for k in idx:
            if flat[k] < 0:
                ii, jj = np.unravel_index(k, sl.shape)
                found.append((flat[k], S[ii, jj], T[ii, jj], a, masses[ii, jj].copy()))
    found.sort(key=lambda r: r[0])
    gmin = found[0][0] if found else 0.0
    # local refinement of the best few
    ref = []
    for (v, s, t, a, _) in found[:10]:
        def obj(z):
            ss = lo + (b - lo) / (1 + np.exp(-z[0]))
            tt = b + (hi - b) / (1 + np.exp(-z[1]))
            sl, _ = slack_grid(f, np.array([ss]), np.array([tt]), z[2])
            return float(np.ravel(sl)[0])
        zs = np.log((s - lo) / (b - s)) if s > lo else -40.0
        zt = np.log((t - b) / (hi - t)) if t < hi else 40.0
        r = minimize(obj, [zs, zt, a], method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-15, maxiter=3000))
        ss = lo + (b - lo) / (1 + np.exp(-r.x[0]))
        tt = b + (hi - b) / (1 + np.exp(-r.x[1]))
        ms = np.ravel(piece_masses(np.array([ss]), np.array([tt]), r.x[2]))
        ref.append((r.fun, ss, tt, r.x[2], ms))
    allc = found[:n_keep] + ref
    allc.sort(key=lambda r: r[0])
    return (min(gmin, ref[0][0]) if ref else gmin), allc


for rnd in range(args.rounds):
    val = lp.solve()
    f = lp.y.copy()
    f[kb:] += 1.0
    gmin, cands = search(f, args.nadd)
    U = float(np.dot(f, lp.mu)) + max(0.0, -gmin)
    print(f"round {rnd}: LP value L = {val:.10f}  int f dmu = {np.dot(f, lp.mu):.10f}  min slack = {gmin:+.3e}  "
          f"U = {U:.10f}  (target {target:.10f})  cols={len(lp.vals)} new={len(cands)}", flush=True)
    if gmin > -1e-7:
        break
    for (v, s, t, a, ms) in cands:
        lp.add(ms, ('exp', float(s), float(t), float(a)))

# (D2) check for the final f
if args.mono:
    w = np.diff(edges)
    suffix = np.cumsum((f[:kb] * w[:kb])[::-1])[::-1]
    print(f"(D2) min over edges of int_y^b f - (1-delta)(b-y) = {np.min(suffix - (1 - delta) * (b - edges[:kb])):+.3e}")
print(f"FINAL: L = {val:.10f}, U = {U:.10f}, target = {target:.10f}, U - target = {U - target:+.3e}")
pickle.dump(dict(edges=edges, f=f, mu=lp.mu, kb=kb, delta=delta, target=target, L=val, U=U),
            open(f"/tmp/cert_{args.case}_{m}_{b}_{delta}_{args.mono}.pkl", "wb"))
