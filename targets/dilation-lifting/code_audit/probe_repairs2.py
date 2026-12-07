"""Hostile audit: probes of candidate repairs of Lemma M' on normalized scales (V(b) = 1, x-scale fixed). Evidence only.

(R1) V nondecreasing on all of K (monotone density): optimizer, parameters bounded (|log| <= 8), V <= 1e6.
(R2) Family V = 1 - x on (-inf, 0], V = 1 + eps x on [0, R), b = eta > 0 (so V'(b-) = eps > 0): scan of how far b may be
     from the argmin 0 while Lemma M' still fails; mpmath with closed-form x-integrals (verify_M2.lhs_rhs).
Usage: python3 probe_repairs2.py SEED NSTARTS
"""
import sys
import numpy as np
from scipy.optimize import minimize
from mpmath import mp, inf
import attack_M2 as A
from verify_M2 import lhs_rhs

np.seterr(all="ignore")
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
NST = int(sys.argv[2]) if len(sys.argv) > 2 else 20


def build_mono(theta, nl, nr, right_inf):
    """V(0) = 1, first right slope c_1 = 1 (x-scale), V nondecreasing on all of K; finite left end."""
    if np.max(np.abs(theta)) > 8:
        return None
    k = 0
    c = [1.0]
    for _ in range(nr - 1):
        c.append(c[-1] + np.exp(theta[k])); k += 1
    rlen = [np.exp(theta[k + i]) for i in range(nr - (1 if right_inf else 0))]; k += len(rlen)
    d = [c[0] / (1 + np.exp(theta[k]))]; k += 1
    for _ in range(nl - 1):
        d.append(d[-1] / (1 + np.exp(theta[k]))); k += 1
    llen = [np.exp(theta[k + i]) for i in range(nl)]; k += nl
    pieces, x, V = [], 0.0, 1.0
    for i in range(nr):
        if i == nr - 1 and right_inf:
            pieces.append((x, np.inf, V, c[i], True))
        else:
            pieces.append((x, x + rlen[i], V, V + c[i] * rlen[i], True)); x, V = x + rlen[i], V + c[i] * rlen[i]
    if V > 1e6:
        return None
    x, V = 0.0, 1.0
    for i in range(nl):
        x2, V2 = x - llen[i], V - d[i] * llen[i]
        if V2 <= 1e-6:
            return None
        pieces.append((x2, x, V2, V, False)); x, V = x2, V2
    return pieces


def npar(cfg):
    nl, nr, ri = cfg
    return (nr - 1) + (nr - (1 if ri else 0)) + 2 * nl + 2


def obj(theta, cfg):
    m = np.exp(theta[-2]); delta = 1 / (1 + np.exp(-theta[-1]))
    if not (0.05 <= m <= 50 and 0.005 <= delta <= 0.995):
        return 10.0
    pcs = build_mono(theta[:-2], *cfg)
    if pcs is None:
        return 10.0
    dl, dr, G, err = A.evaluate(pcs, m, delta, npts=4000)
    if not np.isfinite(dl) or abs(err) > 1e-8 or not (1e-7 < G < 1 - 1e-7) or dr < 1e-5:
        return 10.0
    return 1.0 - dl / dr


best = (np.inf, None)
for it in range(NST):
    cfg = (int(rng.integers(1, 4)), int(rng.integers(1, 4)), bool(rng.integers(2)))
    th0 = rng.normal(0, 1.2, size=npar(cfg))
    th0[-2] = rng.uniform(np.log(0.1), np.log(20)); th0[-1] = rng.normal(0, 2)
    if obj(th0, cfg) >= 10:
        continue
    r = minimize(obj, th0, args=(cfg,), method="Nelder-Mead", options={"maxfev": 4000, "fatol": 1e-13})
    print(f"R1 start {it} cfg={cfg} rel={r.fun:+.4e}", flush=True)
    if r.fun < best[0]:
        best = (r.fun, (cfg, r.x))
print("R1 (monotone V, normalized) best rel:", best[0])
if best[1] is not None:
    cfg, th = best[1]
    pcs = build_mono(th[:-2], *cfg)
    m, d = np.exp(th[-2]), 1 / (1 + np.exp(-th[-1]))
    print("   m", m, "delta", d, "pieces", [tuple(float(v) for v in np.round(p[:4], 6)) for p in pcs])
    print("   fine grid (1-LHS, 1-RHS, G, normerr):", A.evaluate(pcs, m, d, npts=40000))

mp.dps = 20
print("R2: K=(-inf,R), V=1-x (x<0), 1+eps*x (0<x<R), b=eta: min over delta in {0.01,0.1,0.3,0.5} of (LHS-RHS)/(1-RHS)")
for m in ["0.5", "1", "2"]:
    for eps in ["0.01", "0.1", "0.3", "1"]:
        for eta in ["0.1", "1", "3"]:
            for R in [10, 30, 100]:
                if float(eta) >= R:
                    continue
                worst = min((lambda t: ((t[0] - t[1]) / (1 - t[1]), d))(lhs_rhs(m, d, inf, R, eps, eta))
                            for d in ["0.01", "0.1", "0.3", "0.5"])
                if worst[0] < 0:
                    print(f"   FAIL m={m} eps={eps} b={eta} R={R}: rel={mp.nstr(worst[0], 4)} at delta={worst[1]}; "
                          f"V'(b-)*(b-argmin)/V(b) = {float(eps) * float(eta) / (1 + float(eps) * float(eta)):.3g}",
                          flush=True)
print("R2 done (cases not printed satisfy Lemma M' for all four delta)")
