"""2D Knothe ray LP, consistent sweep with column-edge starting points (usage: python t16_knothe_sweep.py)."""
import numpy as np, time
from knothe2d_lp import knothe_lp
cases = {'two-level 0.4/1.6': lambda x: np.where(x < 0.5, 0.4, 1.6), 'linear 0.3+1.2x': lambda x: 0.3 + 1.2 * x,
         'steep 0.1+2.5x': lambda x: 0.1 + 2.5 * x, 'V-shape': lambda x: 0.3 + 2.0 * np.abs(x - 0.5),
         'concave cap': lambda x: 1.4 - 4.0 * (x - 0.5) ** 2, 'constant 1.0': lambda x: 1.0 + 0 * x}
for delta in [0.25, 0.5, 0.8]:
    for name, hf in cases.items():
        out = []
        for (n1, d2, nxc, nh) in [(30, 0.04, 2, 41), (40, 0.03, 2, 61)]:
            r = knothe_lp(hf, delta, n1=n1, d2=d2, nx_per_col=nxc, heights=tuple(np.linspace(0, 1.0, nh)), method='highs-ipm', edges=True)
            out.append(f"{r['ratio']:.4f}" if r['status'] == 0 else 'fail')
        print(f"delta={delta} {name:18s} ratio (30 cols / 40 cols, edge rays) = {out[0]} / {out[1]}   fibrewise-extremal/target = {r['fibrewise']/r['target']:.4f}", flush=True)
