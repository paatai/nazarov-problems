"""Freeze the LP design into ub_design.json (float64 values are used as exact dyadic rationals)."""
import json
import numpy as np
from ub_explore import design

DEG, XC, KAPPA, MARGIN = 10, 1.02, 0.1, 5e-5
d = design(DEG, XC, KAPPA, MARGIN, rounds=8)
out = {
    "deg": DEG, "xc": d.xc, "xE": d.xE, "xs": d.xs, "kappa": KAPPA, "margin": MARGIN,
    "US": float(d.us), "UE": float(d.uE),
    "coef": [float(c) for c in d.coef], "C": float(d.C),
}
json.dump(out, open("ub_design.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("xc", "xs", "C")}))
F, _, worst = d.check(nx=1500, nt=3000)
print("float check worst F (tau>=tau0):", worst)
