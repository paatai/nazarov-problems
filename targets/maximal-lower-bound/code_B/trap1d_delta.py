"""Scaling of sup_t (e(t) - 1) with delta for the box and trapezoid operators (t in [1.02 rho_K, 1))."""
import sys, time
import numpy as np
from trap1d import hier_int, trap_max, e_curve, Rp
from oned import level_data
for spec in sys.argv[1:]:
    d, K, q = spec.split(":"); d = float(d); K = int(K); q = int(q)
    blocks, ell, gaps = hier_int(2, d, K, q)
    EA = 2 ** K * q; rho = EA / ell
    if 1.02 * rho > 0.95:
        print(f"delta={d} K={K} q={q}: skipped, t-range [1.02 rho_K, 0.999] too narrow (rho_K={rho:.3f})")
        continue
    g = np.zeros(3 * ell)
    for (a, b) in blocks:
        g[ell + a: ell + b] = 1.0
    t0 = time.time()
    Mt = trap_max(g, ell + 2, False)
    ts = np.linspace(1.02 * rho, 0.999, 500)
    et = e_curve(Mt, EA, ts)
    s = np.array([a for a, b in blocks], float); e_ = np.array([b for a, b in blocks], float)
    ec = np.array([t * level_data(s, e_, t)[2] / EA for t in ts])
    ideal = 2 * (1 - ts[0])
    print(f"delta={d:<8} K={K} q={q:4d} ell={ell:5d} rho_K={rho:.3f} gaps={gaps} [{time.time()-t0:.0f}s]: "
          f"sup(e-1): box {ec.max()-1:.4f} trap {et.max()-1:.4f} | mean(e-1): box {ec.mean()-1:.4f} "
          f"trap {et.mean()-1:.4f} | (sup trap)/sqrt(delta) {(et.max()-1)/np.sqrt(d):.3f} "
          f"(sup trap)/delta {(et.max()-1)/d:.3f}", flush=True)
