"""Case (1): H = P_{n-1} + span{e_D}.  Weight W_L = semicircle on [1/2-L/2, 1/2+L/2] (normalised, int W_L = 1),
t = (2x-1)/L, Chebyshev-U basis U_k(t) (orthonormal in L^2(W_L)), e^{iDx} = e^{iD/2} e^{i Lam t}, Lam = D L/2,
e^{i Lam t} = sum_k c_k U_k(t), c_k = (2/Lam) i^k (k+1) J_{k+1}(Lam).
Gram-Schmidt with e_D last: g = R/||R||, R = sum_{k>=n} c_k U_k.  Reports sup_{x in I}|g| (I <-> |t| <= 1/L).
Double precision is enough here: no Gram matrix is inverted.  Evidence only."""
import os, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np
from scipy.special import jv

def g_sup(n, D, L, ngrid=4001):
    Lam = D * L / 2.0
    K = int(max(n, Lam) + 60 + 12 * Lam ** (1 / 3)) + 1
    k = np.arange(n, K)
    c = (2.0 / Lam) * (1j) ** (k % 4) * (k + 1) * jv(k + 1, Lam)
    nrm = np.sqrt(np.sum(np.abs(c) ** 2))
    t = np.linspace(-1.0 / L, 1.0 / L, ngrid)
    phi = np.arccos(t)
    R = np.zeros_like(t, dtype=complex)
    for kk, ck in zip(k, c):
        R += ck * np.sin((kk + 1) * phi) / np.sin(phi)
    return np.abs(R).max() / nrm, nrm

if __name__ == "__main__":
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "single_point_scan.txt"), "w")
    def say(s=""):
        print(s, flush=True); out.write(s + "\n")
    say("sup_I |g| for GS (P_{n-1} first, e_D last), semicircle weight on an interval of length L centred at 1/2")
    ratios = np.round(np.arange(0.30, 3.001, 0.01), 3)
    for L in (3.0, 2.5, 2.0, 1.5):
        say(f"\nL = {L}:  critical ratio D/n = 2/L = {2/L:.4f};  crossing-inside-I window D/n in [2/L, 2/sqrt(L^2-1)] = "
            f"[{2/L:.4f}, {2/np.sqrt(L*L-1):.4f}]")
        for n in (16, 64, 256, 1024):
            vals = np.array([g_sup(n, r * n, L, 1201)[0] for r in ratios])
            i = vals.argmax()
            crit = g_sup(n, 2 * n / L, L)[0]
            say(f"  n={n:5d}: max over D/n in [0.3,3] of sup_I|g| = {vals.max():7.4f} at D/n = {ratios[i]:.2f};  "
                f"at D = 2n/L: {crit:7.4f};  crit/n^(1/6) = {crit / n ** (1/6):.4f}")
        # profile for n = 256
        n = 256
        prof = [(r, g_sup(n, r * n, L, 1201)[0]) for r in (0.4, 0.5, 0.6, 0.65, 2/L*0.95, 2/L, 2/L*1.03, 2/np.sqrt(L*L-1), 2/np.sqrt(L*L-1)*1.05, 1.2, 1.5, 2.0, 3.0)]
        say("  profile n=256: " + ", ".join(f"{r:.3f}:{v:.3f}" for r, v in prof))
    out.close()
