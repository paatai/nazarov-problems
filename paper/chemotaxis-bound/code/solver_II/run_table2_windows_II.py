"""Table 2 computation of inside_rim.py (same mesh, fluxes, time step and masks; uses its run_masked), printed
with more digits and for nested time windows T/2 <= t <= T + m s_T, m = 10, 30, 100, together with the
equilibrium value max e^H/||e^H||_1. Used for item (f): the supremum at depth delta = 0.3 never exceeds the
equilibrium value. Usage: python3 run_table2_windows_II.py [gamma T] ... (default: 1e4 1 1e5 1 1e5 4). Evidence only."""
import sys
import time

import numpy as np

from inside_rim import run_masked
from radial_fp import R1, build_faces, equilibrium_max, factor, operator


def windows(g, T, cfar=1.0, dt_fac=0.02, t_end_sig=100.0, marks=(10.0, 30.0, 100.0)):
    t0 = time.time()
    ell = np.sqrt(1.0 + T * (g - 8.0) / 2.0)
    sig = np.sqrt(32.0 * (ell ** 4 - 1.0) / ((g - 16.0) * (g - 8.0) ** 2))
    faces = build_faces(g, ell + 10.0 + 4.0 * np.sqrt(T), h_far=cfar * g ** -0.5)
    c, hc, lo, di, up, ang = operator(faces, g)
    dt = dt_fac * sig
    nsteps = int(np.ceil((T + t_end_sig * sig) / dt))
    gs = 1.0 - 1.0 / np.sqrt(2.0)
    cp, inv, lw = factor(lo, di, up, ang, 0, gs * dt)
    Q0 = np.zeros(c.size)
    Q0[int(np.searchsorted(faces, ell) - 1)] = 1.0
    dens = 1.0 / (2.0 * np.pi * c * hc)
    deltas = [0.0, 0.01, 0.03, 0.1, 0.3]
    lims = np.array([int(np.searchsorted(faces, R1 - d + 1e-14) - 1) if d > 0 else int(np.searchsorted(faces, R1 - 1e-14))
                     for d in deltas], dtype=np.int64)
    out, am = run_masked(cp, inv, lw, Q0, nsteps, gs, dens, lims, 1)
    tt = dt * np.arange(out.shape[0])
    eq = equilibrium_max(g)
    print(f"(gamma, T) = ({g:.0e}, {T:g}): s_T = {sig:.6f}, equilibrium max e^H/||e^H||_1 = {eq:.6f} "
          f"({time.time() - t0:.0f}s)", flush=True)
    for m in marks:
        if m > t_end_sig:
            continue
        w = (tt >= 0.5 * T) & (tt <= T + m * sig)
        pk = out[w].max(axis=0)
        jd = int(np.argmax(np.where(w, out[:, 4], -1.0)))
        print(f"   T/2 <= t <= T + {m:g} s_T: global {pk[-1]:.6f}; delta = 0, 0.01, 0.03, 0.1, 0.3: "
              + ", ".join(f"{p:.6f}" for p in pk[:-1])
              + f"; delta = 0.3 sup attained at t = {tt[jd]:.5f}, minus equilibrium = {pk[4] - eq:+.2e}", flush=True)


if __name__ == "__main__":
    args = [float(a) for a in sys.argv[1:]] or [1e4, 1.0, 1e5, 1.0, 1e5, 4.0]
    for i in range(0, len(args), 2):
        windows(args[i], args[i + 1])
