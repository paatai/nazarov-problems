"""Table 1, solver (II), ring data at T = 1 (radial_fp.py, unchanged).
Reported quantity: max of sup_x rho(x,t) over T/2 <= t <= T + 30 s_T, s_T = sd of the arrival time tau_1.
Usage: python3 run_table1_ring_II.py [gamma ...]      (default: 1e3 1e4 1e5 1e6). Evidence only."""
import sys
import time

from radial_fp import equilibrium_max, simulate

# Settings of the runs reported in Table 1. h_far = width of the uniform far-field mesh (r >= 3);
# dt = dt_fac * s_T. radial_fp.py defaults: h_far = 0.02, dt_fac = 0.01, t_end_sig = 30, flux = "hybrid".
SETTINGS = {
    1e3: dict(),                       # h_far = 0.02 (= 0.63 gamma^-1/2), dt = 0.01 s_T
    1e4: dict(cfar=1.0),               # h_far = gamma^-1/2,               dt = 0.01 s_T
    1e5: dict(cfar=1.0),               # h_far = gamma^-1/2,               dt = 0.01 s_T
    1e6: dict(cfar=2.0, dt_fac=0.02),  # h_far = 2 gamma^-1/2,             dt = 0.02 s_T
}

if __name__ == "__main__":
    gammas = [float(a) for a in sys.argv[1:]] or sorted(SETTINGS)
    for g in gammas:
        kw = SETTINGS[g]
        t0 = time.time()
        o = simulate(g, **kw)
        hfar = kw["cfar"] * g ** -0.5 if "cfar" in kw else 0.02
        tau = (o["t_peak"] - 1.0) / o["sigma"]
        print(f"RING(II) gamma={g:.0e} T=1 h_far={hfar:.5f} ({hfar * g ** 0.5:.2f} gamma^-1/2) "
              f"dt={kw.get('dt_fac', 0.01)} s_T peak={o['peak']:.5f} t_peak={o['t_peak']:.5f} "
              f"(t_peak-T)/s_T={tau:.2f} r_peak={o['r_peak']:.4f} N={o['N']} |mass-1|={abs(o['mass'] - 1):.1e} "
              f"eq={equilibrium_max(g):.5f} ({time.time() - t0:.0f}s)", flush=True)
