"""Hostile audit B: numerics for the explicit bases of Theorem B1 (constructor_B.md §3), which no script of code_B
computes.  H = P_{n-1} + span{e_D}, weight W_L with L = 1.24 for D <= 1.17(n+1) and L = 3 above; basis U_k(t), k < n,
and g = R/||R||, R = sum_{k>=n} c_k U_k, c_k = (2/Lam) i^k (k+1) J_{k+1}(Lam), Lam = D L/2.
Only ratios c_k/c_n matter (g is scale invariant), so J_{k+1}(Lam)/J_{n+1}(Lam), k >= n, is obtained by Miller's
backward recurrence (no underflow for D << n; this is what broke the n = 1024 rows of single_point_scan.txt).
Reports, per n: max over D of sup_I|g| (fine grid of I), the D/n where it occurs, the U-block sup, the resulting
C = max{(M/m)^(1/2), max(U-block, sup g) (mM)^(1/4)} (Lemma rescale), and kappa = ||R||^2 in the above regime
(the proof needs kappa >= 0.8243).  Evidence only.  Writes switched_bases.txt."""
import os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.special import jv

def ratios(n, Lam, extra=None):
    """y_k ~ J_k(Lam)/J_{n+1}(Lam) for k = n+1..K (backward recurrence from K' >> K)."""
    K = int(max(n + 1, Lam) + 14*max(Lam, 1)**(1/3) + 60)
    Kp = K + 80
    y = np.zeros(Kp + 2)
    y[Kp + 1] = 0.0; y[Kp] = 1e-300
    for k in range(Kp, n + 1, -1):           # y_{k-1} = (2k/Lam) y_k - y_{k+1}
        y[k - 1] = (2*k/Lam)*y[k] - y[k + 1]
        if abs(y[k - 1]) > 1e250:
            y[k - 1:Kp + 2] *= 1e-250
    y = y[n + 1:K + 1]
    return y/y[0], K

def usum(kk, c, phi, block=128):
    """sum_k c_k U_k(cos phi), evaluated in blocks of k."""
    R = np.zeros(len(phi), dtype=complex); sp = np.sin(phi)
    for i in range(0, len(kk), block):
        R += c[i:i + block] @ (np.sin(np.outer(kk[i:i + block] + 1, phi))/sp)
    return R

def g_data(n, D, L, ngrid=6001):
    """(sup_I |g|, kappa = ||R||^2 relative to ||e^{iLam t}|| = 1; kappa is only meaningful in the above branch)."""
    Lam = D*L/2
    t = np.linspace(-1/L, 1/L, ngrid)
    phi = np.arccos(t)
    if Lam > n + 2:          # R = e^{iLam t} - S_n, no cancellation since kappa is not small here
        kk = np.arange(0, n)
        c = (2/Lam)*(1j)**(kk % 4)*(kk + 1)*jv(kk + 1, Lam)
        kap = 1 - np.sum(np.abs(c)**2)
        R = np.exp(1j*Lam*t) - usum(kk, c, phi)
        return np.abs(R).max()/np.sqrt(kap), kap
    y, K = ratios(n, Lam)    # R = sum_{k>=n} c_k U_k, up to a common factor
    kk = np.arange(n, K)
    c = (1j)**(kk % 4)*(kk + 1)*y[:len(kk)]
    R = usum(kk, c, phi)
    return np.abs(R).max()/np.sqrt(np.sum(np.abs(c)**2)), float("nan")

def ublock_sup(n, L, ngrid=6001):
    t = np.linspace(-1/L, 1/L, ngrid); phi = np.arccos(t)
    return max(np.abs(np.sin((k + 1)*phi)/np.sin(phi)).max() for k in range(n))

def consts(L):
    b = (1 - L**-2)**-0.5
    return b, b**0.5, (2/np.sqrt(np.pi*L))*(1 - L**-2)**0.125

if __name__ == "__main__":
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "switched_bases.txt"), "w")
    def say(s=""):
        print(s, flush=True); out.write(s + "\n"); out.flush()
    # cross-check of the recurrence against direct Bessel values where both are representable
    for n, D in ((16, 5.0), (64, 40.0), (256, 250.0)):
        Lam = D*1.24/2
        y, K = ratios(n, Lam)
        kk = np.arange(n + 1, n + 1 + 20)
        direct = jv(kk, Lam)/jv(n + 1, Lam)
        say(f"recurrence check n={n} Lam={Lam}: max rel err of J_k/J_(n+1), k<=n+20: "
            f"{np.max(np.abs(y[:20] - direct)/np.abs(direct)):.1e}")
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_B"))
    from single_point_scan import g_sup as g_sup_B
    for n, D, L in ((16, 10.0, 1.24), (64, 70.0, 1.24), (64, 90.0, 3.0), (256, 400.0, 3.0)):
        say(f"cross-check with code_B/single_point_scan.g_sup, n={n}, D={D}, L={L}: "
            f"{g_data(n, D, L, 1201)[0]:.6f} vs {g_sup_B(n, D, L, 1201)[0]:.6f}")
    say("\nTheorem B1 bases (L = 1.24 for D <= 1.17(n+1), L = 3 above); grid of 6001 points of I")
    say("n | below: max sup_I|g| (at D/n) | above: max sup_I|g| (at D/n), min kappa | U-block sup (L=1.24 / 3) | C below / above")
    ns = [int(s) for s in sys.argv[1].split(",")] if len(sys.argv) > 1 else [2, 3, 4, 8, 16, 64, 256, 1024]
    for n in ns:
        Ds_b = np.concatenate([np.linspace(1e-3, 1.0, 12)*1.17*(n + 1), np.linspace(1.0, 1.17*(n + 1), 140)])
        Ds_a = 1.17*(n + 1)*np.concatenate([np.linspace(1.0, 1.6, 90), np.linspace(1.6, 8.0, 90)])
        ngrid = 6001 if n <= 256 else 12001
        gb = [(g_data(n, D, 1.24, ngrid)[0], D/n) for D in Ds_b]
        ga = [(g_data(n, D, 3.0, ngrid)) + (D/n,) for D in Ds_a]
        mb = max(gb); ma = max((x[0], x[2]) for x in ga); kmin = min(x[1] for x in ga)
        ub124 = ublock_sup(n, 1.24, ngrid); ub3 = ublock_sup(n, 3.0, ngrid)
        b, s124, q124 = consts(1.24); b3, s3, q3 = consts(3.0)
        Cb = max(s124, max(mb[0], ub124)*q124); Ca = max(s3, max(ma[0], ub3)*q3)
        say(f"n={n:5d} | {mb[0]:.4f} ({mb[1]:.3f}) | {ma[0]:.4f} ({ma[1]:.3f}), kappa>={kmin:.4f} | {ub124:.4f} / {ub3:.4f} | "
            f"{Cb:.4f} / {Ca:.4f}")
    out.close()
