"""Check a piecewise-constant dual certificate f against condition (D1), reduced by Prop. 2.4 ([FG, Thm 2]) to
probabilities with density ∝ e^{a x} on segments [s, t], s < b < t.  Also checks (D2), (D3).
f = y + 1_{[b, hi]} on cells (y = LP dual, cells = [e_i, e_{i+1}]); optional eps added on cells left of b.
Usage: python3 verify_dual.py PKL [--eps 1e-4] [--ns 120 --nt 120 --na 161 --amax 3000] [--mono 1]"""
import argparse, pickle
import numpy as np
from scipy.optimize import minimize

ap = argparse.ArgumentParser()
ap.add_argument("pkl")
ap.add_argument("--eps", type=float, default=1e-4)
ap.add_argument("--ns", type=int, default=120)
ap.add_argument("--nt", type=int, default=120)
ap.add_argument("--na", type=int, default=161)
ap.add_argument("--amax", type=float, default=3000.0)
ap.add_argument("--delta", type=float, default=None)
ap.add_argument("--mono", type=int, default=1)
ap.add_argument("--b", type=float, default=None)
args = ap.parse_args()

d = pickle.load(open(args.pkl, "rb"))
e = np.asarray(d["edges"], float)
y = np.asarray(d["y"], float)
mu = np.asarray(d["mu"], float)
N = len(e) - 1
# recover b index and delta
delta = args.delta
if delta is None:
    import re
    delta = float(re.findall(r"_([0-9.e-]+)_\d\.pkl$", args.pkl)[0]) if args.pkl.count("_") >= 5 else 0.5
kb = int(d.get("kb", -1))
if kb < 0:
    if args.b is None:
        raise SystemExit("need --b")
    kb = int(np.argmin(np.abs(e - args.b)))
b = e[kb]
f = y.copy()
f[kb:] += 1.0
f[:kb] += args.eps
print(f"N={N} b={b} delta={delta} eps={args.eps}  int f dmu = {np.dot(f, mu):.10f}  target = {d['target']:.10f}")

# (D3)
assert np.all(f[kb:] >= 1.0 - 1e-12) and np.all(f[:kb] >= 0)
# (D2): int_y^b f >= (1-delta)(b-y) for all y in (lo, b): piecewise linear in y, check at edges
if args.mono:
    w = np.diff(e)
    suffix = np.cumsum((f[:kb] * w[:kb])[::-1])[::-1]  # int_{e_i}^b f
    req = (1 - delta) * (b - e[:kb])
    # between edges the difference is linear, so edges suffice
    print(f"(D2) min over edges of int_y^b f - (1-delta)(b-y) = {np.min(suffix - req):+.3e}")


def Fcdf(x, s, t, a):
    """rho([s, x]) for rho ∝ e^{a u} on [s, t]; x clipped to [s, t]. Broadcasting arrays."""
    x = np.clip(x, s, t)
    if a > 0:
        return 1.0 - np.expm1(a * (x - t)) / np.expm1(a * (s - t))
    if a < 0:
        return np.expm1(a * (x - s)) / np.expm1(a * (t - s))
    return (x - s) / (t - s)


def slack(s, t, a):
    Fe = Fcdf(e[None, None, :], s[..., None], t[..., None], a)  # (..., N+1)
    masses = np.diff(Fe, axis=-1)
    intf = masses @ f
    G = 1.0 - Fcdf(b, s, t, a)
    return intf - np.clip(G, 0, 1) ** delta


lo, hi = e[0], e[-1]
# s grid: dense near b and near lo; t grid: dense near b
s_grid = np.unique(np.concatenate([lo + (b - lo) * np.linspace(0, 1, args.ns, endpoint=False),
                                   b - (b - lo) * np.geomspace(1e-5, 1, args.ns // 2)]))
s_grid = s_grid[(s_grid >= lo) & (s_grid < b)]
t_grid = np.unique(np.concatenate([b + (hi - b) * np.linspace(0, 1, args.nt + 1)[1:],
                                   b + (hi - b) * np.geomspace(1e-5, 1, args.nt // 2)]))
t_grid = t_grid[(t_grid > b) & (t_grid <= hi)]
a_grid = np.concatenate([-np.geomspace(1e-3, args.amax, args.na // 2)[::-1], [0.0], np.geomspace(1e-3, args.amax, args.na // 2)])
a_grid = a_grid / (hi - lo) * 2.0  # slopes relative to domain length 2
S, T = np.meshgrid(s_grid, t_grid, indexing="ij")
best = []
gmin = np.inf
for a in a_grid:
    sl = slack(S, T, a)
    k = np.unravel_index(np.argmin(sl), sl.shape)
    best.append((sl[k], S[k], T[k], a))
    gmin = min(gmin, sl[k])
best.sort()
print(f"grid: {len(s_grid)} x {len(t_grid)} x {len(a_grid)}; min slack on grid = {best[0][0]:+.4e} at s={best[0][1]:.5f} "
      f"t={best[0][2]:.5f} a={best[0][3]:.4g}")
for row in best[:5]:
    print("   ", " ".join(f"{v:.6g}" for v in row))


def obj(z):
    s = lo + (b - lo) / (1 + np.exp(-z[0]))
    t = b + (hi - b) / (1 + np.exp(-z[1]))
    a = z[2]
    return float(np.ravel(slack(np.array([s]), np.array([t]), a))[0])


refined = []
for (v, s, t, a) in best[:12]:
    zs = np.log((s - lo) / (b - s)) if s > lo else -30.0
    zt = np.log((t - b) / (hi - t)) if t < hi else 30.0
    r = minimize(obj, [zs, zt, a], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14, maxiter=4000))
    refined.append((r.fun, r.x))
refined.sort(key=lambda r: r[0])
z = refined[0][1]
print(f"refined min slack = {refined[0][0]:+.4e} at s={lo + (b - lo) / (1 + np.exp(-z[0])):.6f} "
      f"t={b + (hi - b) / (1 + np.exp(-z[1])):.6f} a={z[2]:.5g}")
