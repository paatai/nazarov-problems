"""N5: locate the intermediate-tau dip of c(tau) for (k0,m)=(1,3), a=0.8, p=q=2, and test its stability in N.
A dip that deepened with N would be evidence against uniform K-closedness; a stable dip is consistent with it.
"""
import numpy as np
from n2_minweight_frame import run

if __name__ == "__main__":
    taus = np.logspace(-4, 0.3, 44)
    for N in [200, 320, 480]:
        res, ct = run(0.8, 1.0, 3.0, N, taus)
        i = ct[:, 0].argmin()
        R = np.sqrt(max(taus[i] ** (-1.0 / 2.0) - 1, 0))  # <R>^{2p(m-k0)} = <R>^8 = tau^{-2}, so <R>^2 = tau^{-1/2}
        print(f"N={N}: c_k0={res['k0'][0]:.4f} c_m={res['m'][0]:.4f} min_tau c={ct[i,0]:.4f} at tau={taus[i]:.3e} (R~{R:.2f})",
              flush=True)
        print("   even profile:", " ".join(f"{v:.3f}" for v in ct[:, 0]), flush=True)
