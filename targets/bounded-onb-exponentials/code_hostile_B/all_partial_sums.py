"""Hostile audit B: are ALL partial sums A_{a,b}(phi) = sum_{k=a}^{b} i^k J_k(Lam) e^{ik phi} (no condition (3.1))
bounded uniformly in Lam, phi, a <= b?  sup_{a<=b}|A_{a,b}(phi)| = diam{P(k)} over all k, including the empty sum 0,
where P(k) = sum_{j<=k}.  Side observation only (Lemma 3.3 does not claim this).  Writes all_partial_sums.txt."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.special import jv
from scipy.spatial import ConvexHull

out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "all_partial_sums.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")

def diam(pts):
    xy = np.column_stack([pts.real, pts.imag])
    try:
        v = pts[ConvexHull(xy).vertices]
    except Exception:                       # collinear points (e.g. phi = 0, pi)
        v = pts
    return float(np.max(np.abs(v[:, None] - v[None, :])))

say("Lam | max over phi of sup_{a<=b} |A_{a,b}(phi)| (phi grid of 1441 points in [0, pi]) | argmax phi | Lam sin(phi)")
for Lam in (0.5, 1.0, 2.0, 5.0, 10.0, 31.6, 100.0, 316.0, 1000.0, 3000.0):
    K = int(np.ceil(Lam + 12*Lam**(1/3) + 60))
    k = np.arange(0, K + 1)
    Jp = jv(k, Lam)
    J = np.concatenate([((-1.0)**k[:0:-1])*Jp[:0:-1], Jp])
    ks = np.arange(-K, K + 1)
    best = (0.0, None)
    for phi in np.linspace(0.0, np.pi, 1441):
        P = np.concatenate([[0j], np.cumsum((1j)**(ks % 4)*J*np.exp(1j*ks*phi))])
        d = diam(P)
        if d > best[0]:
            best = (d, phi)
    say(f"Lam={Lam:7.1f} | {best[0]:.4f} | phi={best[1]:.4f} | {Lam*np.sin(best[1]):.2f}")
out.close()
