"""N4: larger N and another pair of levels (evidence only). p=q=2, KNS example a=0.95 and a=0.8.
Reports c_k0, c_m and inf over a dense tau-grid of c(tau), even/odd separately, and the ratio inf_tau c / min(c_k0, c_m).
"""
import numpy as np
from n2_minweight_frame import run

if __name__ == "__main__":
    for (k0, m) in [(0.5, 2.0), (1.0, 3.0)]:
        taus = np.logspace(-6, 0.3, 40)
        for a in [0.8, 0.95]:
            for N in [260, 400]:
                res, ct = run(a, k0, m, N, taus)
                r_e = ct[:, 0].min() / min(res["k0"][0], res["m"][0])
                r_o = ct[:, 1].min() / min(res["k0"][1], res["m"][1])
                print(f"k0={k0} m={m} a={a} N={N}: c_k0=({res['k0'][0]:.3e},{res['k0'][1]:.3e}) "
                      f"c_m=({res['m'][0]:.3e},{res['m'][1]:.3e}) inf_tau c=({ct[:,0].min():.3e},{ct[:,1].min():.3e}) "
                      f"ratio to min level const=({r_e:.3f},{r_o:.3f})", flush=True)
