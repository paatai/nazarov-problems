"""Scan R_max(M) = max_t ||grad theta(t)||_inf/||grad theta_0||_inf for a list of (datum, M, N, smax).
Usage: python3 scan.py <outfile> datum:M:N:smax [datum:M:N:smax ...]
Appends one line per run to <outfile>; also stores a coarse R(s) history (every 50 steps) and the resolution diagnostic
tail = max over the run (up to the time of R_max) of max_{0.8N/3<|k|} |theta_k| / max_k |theta_k|."""
import sys
import time
from sqg_sim import run

out = sys.argv[1]
for spec in sys.argv[2:]:
    name, M, N, smax = spec.split(":")
    M, N, smax = float(M), int(N), float(smax)
    t0 = time.time()
    Rmax, sR, hist, tail = run(name, M, N, smax, verbose=False, diag=True)
    with open(out, "a") as fh:
        fh.write("datum=%s M=%g N=%d smax=%g Rmax=%.5f s_at_max=%.4f tail=%.1e wall=%.0fs\n" % (name, M, N, smax, Rmax, sR, tail, time.time() - t0))
        fh.write("  hist(s,R): " + " ".join("%.2f,%.3f" % p for p in hist[:: max(1, len(hist) // 40)]) + "\n")
