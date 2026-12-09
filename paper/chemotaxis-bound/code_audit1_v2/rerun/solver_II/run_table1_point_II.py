"""Table 1, solver (II), point data at T = 1 (point_fp.py, unchanged): unit mass at (ell, 0).
Angular modes k = 0..K with K = ceil(Kfac / V^(1/2)), V = (4/gamma) log ell^2; h_far = gamma^-1/2; dt = 0.02 s_T.
Reported quantity: max of rho(r, 0, t) over cells with 0.3 <= r <= 1.2 and T/2 <= t <= T + 10 s_T.
Usage: python3 run_table1_point_II.py [nproc] [gamma ...]   (default: 8 processes; 1e3 3e3 1e4 3e4). Evidence only."""
import sys
import time

from point_fp import point_peak

SETTINGS = {1e3: 7.0, 3e3: 7.0, 1e4: 7.0, 3e4: 6.0}  # Kfac of the reported runs

if __name__ == "__main__":
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    gammas = [float(a) for a in sys.argv[2:]] or sorted(SETTINGS)
    for g in gammas:
        t0 = time.time()
        o = point_peak(g, Kfac=SETTINGS[g], cfar=1.0, dt_fac=0.02, nproc=nproc)
        tau = (o["t_peak"] - 1.0) / o["sigma"]
        print(f"POINT(II) gamma={g:.0e} T=1 Kfac={SETTINGS[g]:g} K={o['K']} N={o['N']} peak={o['peak']:.4f} "
              f"t_peak={o['t_peak']:.5f} (t_peak-T)/s_T={tau:.2f} r_peak={o['r_peak']:.4f} "
              f"peak/g^0.5={o['peak'] / g ** 0.5:.4f} ({time.time() - t0:.0f}s)", flush=True)
