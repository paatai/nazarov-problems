"""Extension of r1_scale.py: larger N, a larger amplitude |m(z*)| (phi = c I0(2|z|) with c = 2), and a resolution check.
Usage: python3 r1_scale_more.py <n> <c_phi> "<N list>" "<delta list>"
"""
import sys
import time
import numpy as np
import r2_check

n = int(sys.argv[1])
r2_check.C_PHI = float(sys.argv[2])
Nlist = [int(v) for v in sys.argv[3].split(",")]
dlist = [float(v) for v in sys.argv[4].split(",")]
sys.argv = [sys.argv[0], str(n)]
import r1_scale as R  # noqa: E402

print("n=%d, c_phi=%g, m(z*)=%.4f, sup|m| on D=%.4f" % (n, r2_check.C_PHI, float(R.mfun(np.array(R.ZS))), np.abs(R.mfun(R.Z[R.inD])).max()), flush=True)
print("%4s %6s %6s %9s %9s %9s %11s %5s" % ("N", "alpha", "delta", "lam", "minrad", "|DPhi|gap", "|DPhi|/lam", "it"), flush=True)
for delta in dlist:
    for N in Nlist:
        for alpha in [0.0, np.pi / 2]:
            t0 = time.time()
            Phi, Phiz, sigma, it, err = R.solve(N, alpha, delta, tol=1e-6, maxit=600)
            d = np.abs(R.Z - R.ZS)
            disc = d <= delta + 1e-12
            circ = np.abs(d - delta) < 0.6 * R.hgrid
            diffs = np.abs(Phi - Phi[R.i0s, R.j0s])
            lam = diffs[disc].max() / delta
            minrad = diffs[circ].min() / delta
            ig = int(round((R.ZS + delta + R.P) / R.hgrid))
            DPhi_gap = np.abs(Phiz[ig, R.j0s]) + np.abs(sigma[ig, R.j0s])
            print("%4d %6.3f %6.3f %9.4f %9.4f %9.4f %11.4f %5d  (%.0fs, err %.1e)" % (N, alpha, delta, lam, minrad, DPhi_gap, DPhi_gap / lam, it, time.time() - t0, err), flush=True)
