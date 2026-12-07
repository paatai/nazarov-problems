"""Scan of the hybrid certificate (hybrid.py) over V = max(1 - eps x, 1 + a x), m = 1, K = (-1000, hi).
Reports, for each configuration, best_c val(c) - target and the values at c = 0 (Lemma M') and c = p(b)."""
import sys
import itertools
import warnings
from hybrid import value

warnings.filterwarnings("ignore")
hi = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
m = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
rows = []
for eps, a, b, delta in itertools.product([1.0, 3.0], [0.003, 0.01, 0.03, 0.1, 0.3], [0.003, 0.01, 0.03, 0.1, 0.3, 1.0],
                                          [0.01, 0.05, 0.2]):
    pairs = [(1.0, -eps), (1.0, a)]
    r0 = value(pairs, -1000.0, hi, m, b, delta, 0.0)
    pb = r0["pb"]
    vals = [r0["val"] - r0["target"]]
    for frac in [0.1, 0.25, 0.5, 0.75, 0.9, 0.97, 0.99, 1.0]:
        r = value(pairs, -1000.0, hi, m, b, delta, frac * pb)
        vals.append(r["val"] - r["target"])
    best = max(vals)
    rows.append((best, eps, a, b, delta, vals[0], vals[-1], 1 - r0["target"]))
    print(f"eps={eps} a={a} b={b} delta={delta}: best={best:+.3e} (rel {best / (1 - r0['target']):+.3e}) "
          f"M'={vals[0]:+.3e} env={vals[-1]:+.3e}", flush=True)
rows.sort()
print("WORST 8 (best_c margin, eps, a, b, delta, M' margin, envelope margin, 1-target):")
for r in rows[:8]:
    print("  ", " ".join(f"{z:+.3e}" if isinstance(z, float) else str(z) for z in r))
print("count best<0:", sum(1 for r in rows if r[0] < 0), "of", len(rows))
