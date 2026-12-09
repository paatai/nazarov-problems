"""2D Knothe ray LP with dense ray starting heights (usage: python t14_knothe_dense.py)."""
import numpy as np, time, sys
from knothe2d_lp import knothe_lp
cases = {'two-level 0.4/1.6': lambda x: np.where(x < 0.5, 0.4, 1.6), 'linear 0.3+1.2x': lambda x: 0.3 + 1.2 * x,
         'steep 0.1+2.5x': lambda x: 0.1 + 2.5 * x, 'V-shape': lambda x: 0.3 + 2.0 * np.abs(x - 0.5)}
for delta in [0.25, 0.5, 0.8]:
    for name, hf in cases.items():
        for (n1, d2, nxc, nh) in [(30, 0.04, 2, 41), (40, 0.03, 2, 61)]:
            t0 = time.time()
            r = knothe_lp(hf, delta, n1=n1, d2=d2, nx_per_col=nxc, heights=tuple(np.linspace(0, 1.0, nh)), method='highs-ipm')
            if r['status'] != 0: print(name, 'status', r.get('msg')); continue
            print(f"delta={delta} {name:18s} n1={n1} d2={d2} rays/col={nxc}x{nh}: ratio={r['ratio']:.4f} (muB={r['muB']:.5f}, target={r['target']:.5f}, fibrewise={r['fibrewise']:.5f}) vars={r['nvar']} {time.time()-t0:.1f}s", flush=True)
