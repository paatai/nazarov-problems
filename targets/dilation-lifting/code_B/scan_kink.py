"""Stress test of Conjecture H on half-lines: three-piece V = max(1 - eps x, 1 + a x, 1 + a R + A (x - R)) on (lo, 1e7),
m = 1, the family where the gamma mixture (c = 0) can fail (steep right kink after a flat stretch).
Usage: python3 scan_kink.py PART NPARTS [lo]"""
import sys
import itertools
import warnings
from hybrid import value

warnings.filterwarnings("ignore")
part, nparts = int(sys.argv[1]), int(sys.argv[2])
lo = float(sys.argv[3]) if len(sys.argv) > 3 else -1e7
near = len(sys.argv) > 4 and sys.argv[4] == "near"  # b close to the mode: where the gamma mixture fails
bfs = [0.001, 0.003, 0.01, 0.03] if near else [0.1, 0.5, 0.9, 2.0]
grid = list(itertools.product([0.3, 1.0, 3.0], [0.003, 0.03, 0.3], [0.3, 3.0, 30.0], [3.0, 30.0, 300.0], bfs,
                              [0.01, 0.1]))
rows = []
for idx, (eps, a, R, A, bf, delta) in enumerate(grid):
    if idx % nparts != part or A <= a:
        continue
    b = bf * R
    pairs = [(1.0, -eps), (1.0, a), (1.0 + a * R - A * R, A)]
    r0 = value(pairs, lo, 1e7, 1.0, b, delta, 0.0)
    pb = r0["pb"]
    vals = [r0["val"] - r0["target"]]
    for frac in [0.1, 0.25, 0.5, 0.75, 0.9, 0.97, 0.99, 1.0]:
        r = value(pairs, lo, 1e7, 1.0, b, delta, frac * pb)
        vals.append(r["val"] - r["target"])
    best = max(vals)
    rel = best / (1 - r0["target"])
    rows.append((rel, best, eps, a, R, A, b, delta, vals[0], vals[-1]))
    print(f"eps={eps} a={a} R={R} A={A} b={b:.4g} delta={delta}: best={best:+.3e} (rel {rel:+.3e}) "
          f"gamma={vals[0]:+.3e} env={vals[-1]:+.3e}", flush=True)
rows.sort()
print("WORST 6 (rel, best, eps, a, R, A, b, delta, gamma, env):")
for r in rows[:6]:
    print("  ", " ".join(f"{z:+.3e}" for z in r))
print("count best<0:", sum(1 for r in rows if r[1] < 0), "gamma<0:", sum(1 for r in rows if r[8] < 0),
      "env<0:", sum(1 for r in rows if r[9] < 0), "of", len(rows))
