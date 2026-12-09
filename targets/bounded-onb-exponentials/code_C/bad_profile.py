"""Profiles of the near-null principal vectors of R (two clusters, W_3).  For thresholds tau, the Christoffel function
K_tau(t) = sum_{s_j < tau} |rho_j(t)|^2 of the spectral subspace, its sup on I and its mass int_I K W, and the
eigenvalues of the concentration operator of that subspace on I (Gram matrix of the rho_j restricted to I).
Evidence only.  Usage: python3 bad_profile.py n r"""
import sys, os
import numpy as np
from bad_subspace_svd import build_Xb, U_table

n = int(sys.argv[1]); r = float(sys.argv[2]); D = r * n
Xb, Xt, K = build_Xb(n, D)
Usv, s, Vh = np.linalg.svd(Xb, full_matrices=False)
t = np.linspace(-1, 1, 4001)
T = U_table(K, t)[n:K]
rho = Usv.T @ T
W = (2 / np.pi) * np.sqrt(1 - t ** 2)            # density in t (dt), probability measure
dt = t[1] - t[0]
inI = np.abs(t) <= 1 / 3
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bad_profile.txt")
with open(path, "a") as f:
    def say(x):
        print(x, flush=True); f.write(x + "\n")
    say(f"# n={n} D/n={r}: s_j (ascending, first 25): " + " ".join(f"{x:.1e}" for x in np.sort(s)[:25]))
    for tau in (0.5, 1e-1, 1e-2, 1e-3, 1e-4, 1e-6):
        bad = s < tau
        if not bad.any():
            continue
        Kt = (np.abs(rho[bad]) ** 2).sum(axis=0)
        massI = (Kt * W)[inI].sum() * dt
        GI = (rho[bad][:, inI] * W[inI]) @ rho[bad][:, inI].conj().T * dt
        ev = np.sort(np.linalg.eigvalsh(GI))[::-1]
        # profile: K_tau at t = 0, 1/3, 0.6, 0.8, 0.9, 0.95, 0.99
        prof = {tt: Kt[np.argmin(np.abs(t - tt))] for tt in (0.0, 1 / 3, 0.6, 0.8, 0.9, 0.95, 0.99)}
        say(f"tau={tau:.0e} dim={int(bad.sum()):3d} supI K={Kt[inI].max():.3e} int_I K W={massI:.3e} "
            f"conc. eigenvalues on I: " + " ".join(f"{x:.1e}" for x in ev[:6]))
        say("    K_tau(t) at t=0,1/3,.6,.8,.9,.95,.99: " + " ".join(f"{v:.2e}" for v in prof.values()))
