"""Hostile audit: (i) a clean delta = 1/2 instance of the failure of Lemma M'; (ii) optimizer probe of two candidate repairs:
  (R1) Lemma M' for V nondecreasing on all of K (monotone density), the cleanest 'hard' case of a boundary gap;
  (R2) Lemma M' with V'(b-) >= 1 (normalized by V(b) = 1 and |b - argmin V| >= 1): b well inside the increasing branch.
Evidence only.  Usage: python3 probe_repairs.py SEED NSTARTS
"""
import sys
import numpy as np
from scipy.optimize import minimize
from mpmath import mp, mpf, quad, sqrt, exp, inf
import attack_M2 as A

np.seterr(all="ignore")
mp.dps = 30

# (i) m = 1, K = (-inf, R), V = max(1, 1 - x), b = 0, delta = 1/2: pi(ds) = e^{-s}(sR+1) ds/(R+1), G_s = sR/(sR+1),
#     LHS = (R+1)^{-1} int_0^inf sqrt(sR (sR+1)) e^{-s} ds, RHS = (G^{-1}/2 + 1/2)^{-1} = R/(R + 1/2).
for R in [2, 3, 5, 10, 50]:
    R = mpf(R)
    lhs = quad(lambda s: sqrt(s * R * (s * R + 1)) * exp(-s), [0, 1, 10, inf]) / (R + 1)
    rhs = R / (R + mpf(1) / 2)
    print(f"(i) m=1 delta=1/2 R={mp.nstr(R, 3)}: LHS={mp.nstr(lhs, 20)} RHS={mp.nstr(rhs, 20)} diff={mp.nstr(lhs - rhs, 6)}"
          f" {'FAIL' if lhs < rhs else 'ok'}")

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
NST = int(sys.argv[2]) if len(sys.argv) > 2 else 20


def build_monotone(theta, nl, nr, right_inf):
    """V nondecreasing on all of K = (-Ltot, R): left slopes 0 <= d_nl <= ... <= d_1 <= c_1 going left."""
    k = 0
    v0 = np.exp(theta[k]); k += 1
    c = [np.exp(theta[k])]; k += 1
    for _ in range(nr - 1):
        c.append(c[-1] + np.exp(theta[k])); k += 1
    rlen = [np.exp(theta[k + i]) for i in range(nr - (1 if right_inf else 0))]; k += len(rlen)
    d = [c[0] / (1 + np.exp(theta[k]))]; k += 1
    for _ in range(nl - 1):
        d.append(d[-1] / (1 + np.exp(theta[k]))); k += 1
    llen = [np.exp(theta[k + i]) for i in range(nl)]; k += nl
    pieces, x, V = [], 0.0, v0
    for i in range(nr):
        if i == nr - 1 and right_inf:
            pieces.append((x, np.inf, V, c[i], True))
        else:
            pieces.append((x, x + rlen[i], V, V + c[i] * rlen[i], True)); x, V = x + rlen[i], V + c[i] * rlen[i]
    x, V = 0.0, v0
    for i in range(nl):
        x2, V2 = x - llen[i], V - d[i] * llen[i]
        if V2 <= 1e-9:
            return None
        pieces.append((x2, x, V2, V, False)); x, V = x2, V2
    return pieces


def obj_mono(theta, cfg):
    nl, nr, ri = cfg
    m = np.exp(theta[-2]); delta = 1 / (1 + np.exp(-theta[-1]))
    if not (0.05 <= m <= 50 and 0.005 <= delta <= 0.995):
        return 10.0
    pcs = build_monotone(theta[:-2], nl, nr, ri)
    if pcs is None:
        return 10.0
    dl, dr, G, err = A.evaluate(pcs, m, delta, npts=4000)
    if not np.isfinite(dl) or abs(err) > 1e-7 or not (1e-9 < G < 1 - 1e-9) or dr < 1e-6:
        return 10.0
    return 1.0 - dl / dr


def obj_far(theta, cfg):
    """General convex V (attack_M2.build) with V(b) = 1 forced by rescaling and V'(b-) >= 1, argmin at distance >= 1."""
    nl, nr, li, ri = cfg
    pcs = A.build(theta[:-2], nl, nr, li, ri)
    if pcs is None:
        return 10.0
    v0 = [pc for pc in pcs if pc[4]][0][2]
    left0 = [pc for pc in pcs if not pc[4]][0]
    if np.isfinite(left0[0]):
        dslope = (left0[3] - left0[2]) / (left0[1] - left0[0])
    else:
        dslope = -left0[2]
    if dslope < v0:  # V'(b-) >= V(b): b well inside the increasing branch (scale-invariant condition)
        return 10.0
    xs = [(pc[0], pc[2]) for pc in pcs if np.isfinite(pc[0])] + [(pc[1], pc[3]) for pc in pcs if np.isfinite(pc[1])]
    xmin = min(xs, key=lambda t: t[1])[0]
    if -xmin * dslope < v0:  # argmin at distance >= V(b)/V'(b-) to the left of b
        return 10.0
    return A.objective(theta, cfg)


best_m, best_f = (np.inf, None), (np.inf, None)
for it in range(NST):
    cfg = (int(rng.integers(1, 4)), int(rng.integers(1, 4)), bool(rng.integers(2)))
    th0 = rng.normal(0, 1.5, size=1 + cfg[1] + (cfg[1] - (1 if cfg[2] else 0)) + 2 * cfg[0] + 2)
    th0[-2] = rng.uniform(np.log(0.1), np.log(20)); th0[-1] = rng.normal(0, 2)
    if obj_mono(th0, cfg) < 10:
        r = minimize(obj_mono, th0, args=(cfg,), method="Nelder-Mead", options={"maxfev": 3000, "fatol": 1e-12})
        print(f"R1 start {it} cfg={cfg} rel={r.fun:+.4e}", flush=True)
        if r.fun < best_m[0]:
            best_m = (r.fun, (cfg, r.x))
    cfg2 = (int(rng.integers(1, 4)), int(rng.integers(1, 4)), bool(rng.integers(2)), bool(rng.integers(2)))
    th1 = rng.normal(0, 1.5, size=A.nparams(cfg2))
    th1[-2] = rng.uniform(np.log(0.1), np.log(20)); th1[-1] = rng.normal(0, 2)
    if obj_far(th1, cfg2) < 10:
        r = minimize(obj_far, th1, args=(cfg2,), method="Nelder-Mead", options={"maxfev": 3000, "fatol": 1e-12})
        print(f"R2 start {it} cfg={cfg2} rel={r.fun:+.4e}", flush=True)
        if r.fun < best_f[0]:
            best_f = (r.fun, (cfg2, r.x))
print("R1 (monotone V) best rel:", best_m[0])
if best_m[1] is not None:
    cfg, th = best_m[1]
    pcs = build_monotone(th[:-2], *cfg)
    print("   m", np.exp(th[-2]), "delta", 1 / (1 + np.exp(-th[-1])), "pieces", [tuple(np.round(p[:4], 5)) for p in pcs])
    print("   fine:", A.evaluate(pcs, np.exp(th[-2]), 1 / (1 + np.exp(-th[-1])), npts=40000))
print("R2 (b far inside increasing branch) best rel:", best_f[0])
if best_f[1] is not None:
    cfg, th = best_f[1]
    pcs = A.build(th[:-2], *cfg)
    print("   m", np.exp(th[-2]), "delta", 1 / (1 + np.exp(-th[-1])), "pieces", [tuple(np.round(p[:4], 5)) for p in pcs])
    print("   fine:", A.evaluate(pcs, np.exp(th[-2]), 1 / (1 + np.exp(-th[-1])), npts=40000))
