"""Resolution study for trap1d: fixed (m, delta, K), level-0 length q cells, q -> infinity."""
import sys, time
import numpy as np
from trap1d import hier_int, trap_max, e_curve, Rp
from oned import level_data

m, d, K = 2, float(sys.argv[1]), int(sys.argv[2])
qs = [int(x) for x in sys.argv[3].split(",")]
ts_fixed = np.array([0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.65, 0.6, 0.55, 0.5])
for q in qs:
    blocks, ell, gaps = hier_int(m, d, K, q)
    Emeas = m ** K * q
    rho = Emeas / ell
    margin = ell
    N = ell + 2 * margin
    g = np.zeros(N)
    for (a, b) in blocks:
        g[margin + a: margin + b] = 1.0
    t0 = time.time()
    Mb = trap_max(g, ell + 2, True)
    Mt = trap_max(g, ell + 2, False)
    s = np.array([a for a, b in blocks], float); e_ = np.array([b for a, b in blocks], float)
    ts = np.linspace(rho * 1.02, 0.999, 400)
    eb, et = e_curve(Mb, Emeas, ts), e_curve(Mt, Emeas, ts)
    ec = np.array([t * level_data(s, e_, t)[2] / Emeas for t in ts])
    print(f"delta={d} K={K} q={q}: ell={ell} rho_K={rho:.3f} gaps={gaps} [{time.time()-t0:.1f}s]"
          f" touch={(Mt[0] > ts[0]) or (Mt[-1] > ts[0])}")
    tf = ts_fixed[ts_fixed > ts[0]]
    print("   t       :", " ".join(f"{x:6.3f}" for x in tf))
    for name, Mv in (("disc_box", Mb), ("disc_trap", Mt)):
        print(f"   {name:9s}:", " ".join(f"{x:6.3f}" for x in e_curve(Mv, Emeas, tf)))
    print("   cont_box :", " ".join(f"{t*level_data(s, e_, t)[2]/Emeas:6.3f}" for t in tf))
    for p in (1.5, 2.0, 3.0):
        ideal = p * (1 - ts[0] ** (p - 1)) / (p - 1)
        print(f"   p={p}: R_p/ideal  cont_box={Rp(ts, ec, p)/ideal:.4f} disc_box={Rp(ts, eb, p)/ideal:.4f}"
              f" disc_trap={Rp(ts, et, p)/ideal:.4f}", flush=True)
