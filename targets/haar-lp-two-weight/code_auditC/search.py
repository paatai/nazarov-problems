"""Adversarial (1+lambda)-ES over multiplicative cascades (evidence only).

Objectives (all should stay bounded if constructor C is right):
  L1lo   : Lemma 1 ratio per interval at a = 1/(p-1) + d (global C)     [proved <= 1]
  L1hi   : Lemma 1 ratio per interval at a = 2/(p-2)                    [proved <= 1]
  class  : step-5 class bound ratio                                      [proved <= 1]
  T3     : C_LT / (C^{2/(p-2)} (1+kappa)^{9/8})                          [claimed <= c_1(p)]
  final  : C_LT^{(p-2)/(2p)} / (C^{1/p} + C_B3^{1/p'} + C_B5^{1/p'})     [claimed bounded, M2 + Prop 2.1]
  ltmt   : C_LT / C_MT (how far (LT) is from the maximal testing; unbounded is allowed)
Usage: python3 search.py OBJ p n iters seed [d]
"""
import sys
import json
import numpy as np
from ev import evaluate, build_from_cascade, lemma1_ratio_perJ

obj, p, n, iters, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
d = float(sys.argv[6]) if len(sys.argv) > 6 else 0.02
pp = p / (p - 1)
a_lo = 1 / (p - 1) + d
a_hi = 2 / (p - 2)
rng = np.random.default_rng(seed)
CMAX = 0.995


def score(g):
    v, w = build_from_cascade(CMAX * np.tanh(g[0]), CMAX * np.tanh(g[1]), n)
    if obj in ("L1lo", "L1hi", "class"):
        a = a_lo if obj == "L1lo" else a_hi
        r = evaluate(v, w, p, avals=(a,), want_per_J=(obj != "class"))
        if obj == "class":
            return r["class_ratio"], r
        return lemma1_ratio_perJ(r, p, a, r["B1"]), r
    r = evaluate(v, w, p)
    C = r["B1"]
    kappa = r["MS"] / C ** (1 / (p - 1))
    if obj == "T3":
        return r["LT"] / (C ** (2 / (p - 2)) * (1 + kappa) ** (9 / 8)), r
    if obj == "final":
        return r["LT"] ** ((p - 2) / (2 * p)) / (C ** (1 / p) + r["B3"] ** (1 / pp) + r["B5"] ** (1 / pp)), r
    if obj == "ltmt":
        return r["LT"] / r["MT"], r
    raise ValueError(obj)


best_overall = (-1, None)
for restart in range(3):
    g = rng.standard_normal((2, 2 ** n - 1)) * rng.uniform(0.3, 3.0)
    s, r = score(g)
    sig = 0.5
    for it in range(iters):
        cand = []
        for _ in range(6):
            gg = g + sig * rng.standard_normal(g.shape) * (rng.random(g.shape) < 0.15)
            sc, rr = score(gg)
            cand.append((sc, gg, rr))
        sc, gg, rr = max(cand, key=lambda z: z[0])
        if sc > s:
            g, s, r = gg, sc, rr
            sig = min(sig * 1.2, 3.0)
        else:
            sig = max(sig * 0.95, 0.05)
    if s > best_overall[0]:
        best_overall = (s, g, r)
s, g, r = best_overall
keys = [k for k in ("B1", "B2", "B3", "B4", "B5", "LT", "MS", "MT", "MTS") if k in r]
C = r["B1"]
info = {k: float(r[k]) for k in keys}
info["kappa"] = float(r["MS"] / C ** (1 / (p - 1)))
if "LT" in r:
    info["LT/C^(2/(p-2))"] = float(r["LT"] / C ** (2 / (p - 2)))
print(json.dumps({"obj": obj, "p": p, "n": n, "seed": seed, "best": s, **info}))
np.save(f"/tmp/auditC_best_{obj}_{p}_{n}_{seed}.npy", g)
