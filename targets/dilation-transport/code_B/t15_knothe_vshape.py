"""V-shape core: refine ray sampling (more starting points per column, column-edge starting points, denser heights)."""
import numpy as np, time
from knothe2d_lp import knothe_lp
hf = lambda x: 0.3 + 2.0 * np.abs(x - 0.5)
for delta in [0.25]:
    for (n1, d2, nxc, nh, edges) in [(30, 0.04, 2, 41, False), (30, 0.04, 2, 41, True), (30, 0.04, 6, 121, True),
                                     (40, 0.03, 2, 61, True), (40, 0.03, 4, 121, True), (60, 0.02, 2, 91, True)]:
        t0 = time.time()
        r = knothe_lp(hf, delta, n1=n1, d2=d2, nx_per_col=nxc, heights=tuple(np.linspace(0, 1.0, nh)), method='highs-ipm', edges=edges)
        if r['status'] != 0: print('status', r.get('msg')); continue
        print(f"delta={delta} V n1={n1} d2={d2} rays/col={nxc}{'+2 edges' if edges else ''} x {nh} heights: ratio={r['ratio']:.4f} (muB={r['muB']:.5f}, target={r['target']:.5f}) vars={r['nvar']} {time.time()-t0:.1f}s", flush=True)
        np.save(f'/tmp/vshape_b_{n1}_{nxc}_{nh}_{int(edges)}.npy', r['b'])
