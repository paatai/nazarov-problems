"""Sanity checks of ev.py: constant weights; comparison with constructor B's evaluator (independent code)."""
import sys
import numpy as np
from ev import evaluate, build_from_cascade

p = 3.0
n = 6
v = np.full(2 ** n, 2.0)
w = np.full(2 ** n, 0.5)
r = evaluate(v, w, p, avals=(0.75,))
eta = 2.0 * 0.5 ** (p - 1)
print("constant: B1", r["B1"], eta, " MS", r["MS"], eta ** (1 / (p - 1)), " MT", r["MT"], eta ** (2 / (p - 2)),
      " MTS", r["MTS"], " B2..B5,LT", [r[k] for k in ("B2", "B3", "B4", "B5", "LT")], " K", r["K_0.75"])

sys.path.insert(0, "/workspace/targets/haar-lp-two-weight/code_B")
try:
    import conds  # constructor B's evaluator
    have_B = True
except Exception as e:  # pragma: no cover
    print("no code_B", e)
    have_B = False

rng = np.random.default_rng(1)
for trial in range(4):
    n = 7
    av = 0.95 * np.tanh(rng.standard_normal(2 ** n - 1))
    aw = 0.95 * np.tanh(rng.standard_normal(2 ** n - 1))
    v, w = build_from_cascade(av, aw, n)
    r = evaluate(v, w, p, avals=(0.6,))
    line = {k: round(r[k], 5) for k in ("B1", "B2", "B3", "B4", "B5", "LT", "MS", "MT", "MTS")}
    print("mine  ", line)
    if have_B:
        names = [x for x in dir(conds) if not x.startswith("_")]
        if trial == 0:
            print("code_B conds exports:", names)
        try:
            cb = conds.all_constants(v, w, p) if hasattr(conds, "all_constants") else None
            print("code_B", cb)
        except Exception as e:
            print("code_B call failed:", e)
