"""Growth in the segment length m of the lower-block twist leakage, with alternating phases
(the phases for which the lower contributions add up coherently), with and without cutoffs.
Uses the functions of dual_twisted_check.py.  Evidence only.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dual_twisted_check as d  # noqa: E402


def main(M_exp=20):
    here = os.path.dirname(os.path.abspath(__file__))
    out = open(os.path.join(here, "growth_alt.txt"), "w")

    def pr(s=""):
        print(s, flush=True)
        out.write(s + "\n")

    M = 2 ** M_exp
    t = d.grid(M)
    kappa, eta = 0.05, 0.03
    pr(f"grid M = 2^{M_exp}; kappa = {kappa}, log twist gamma_k = (k-1) + kappa log k, phases (-1)^k, eta = {eta}")
    pr("max over gamma of R(gamma)|sum_{j<J(gamma)} int_I e_gamma f_j g_j phi_j|  (lower-block twist leakage)")
    pr(f"{'m':>6} | {'eps=0.25':>9} {'eps=0':>9} | {'kappa*S(0.25)':>13} | {'kappa*(log m)^2/2':>17}")
    for m in [32, 64, 128, 256, 512, 1024, 2048]:
        gam, R = d.twisted_segment(m, 0, kappa, "log")
        u = (-1.0) ** np.arange(m) + 0j
        res = []
        for eps in [0.25, 0.0]:
            T, pcs, jj = d.build(gam, R, u, eta, eps, t, keep_pieces=True)
            low = np.zeros(m, complex)
            for j, (P, V) in pcs.items():
                sel = np.where(jj > j)[0]
                if sel.size:
                    low[sel] += d.pair(gam[sel], P, t)
            res.append(np.max(R * np.abs(low)))
        pr(f"{m:6d} | {res[0]:9.5f} {res[1]:9.5f} | {kappa * d.S_analytic(0.25):13.4f} | "
           f"{kappa * math.log(m) ** 2 / 2:17.4f}")
    out.close()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
