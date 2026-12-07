"""N8: is the small-tau plateau of c(tau) in N5 ((k0,m)=(1,3), a=0.8, p=q=2, even part) converging or drifting to 0?
For fixed tau and growing N, report c_N(tau), the phase-space location of the minimizer (rms |x| and rms |xi|) relative to the
crossover radius R(tau), and the level-k0 frame ratio of the minimizer. N <= 640 keeps the Hermite recurrence free of underflow
in the region where h_n is not negligible.
"""
import numpy as np
import scipy.linalg as sla
from n2_minweight_frame import setup, sampling_gram
from common import weight_gram, fourier_side

a, k0, m, p, q = 0.8, 1.0, 3.0, 2, 2
taus = [1e-3, 1e-2, 1e-1, 0.4]
for N in [200, 320, 480, 640]:
    x, dx, H, lam, mu, Hl, Hm = setup(N, a, p, q)
    ev_idx = np.arange(N) % 2 == 0
    ax = 1 + x * x
    W0, W1 = ax ** (p * k0), ax ** (p * m)
    wl = lambda s: (1 + np.abs(lam)) ** ((2 * s - 1) * p + 1)
    wm = lambda s: (1 + np.abs(mu)) ** ((2 * s - 1) * q + 1)
    X2 = weight_gram(H, x * x, dx)
    G0 = weight_gram(H, W0, dx)
    G0 = G0 + fourier_side(G0, N)
    S0 = sampling_gram(Hl, Hm, wl(k0), wm(k0), N)
    sub = np.ix_(ev_idx, ev_idx)
    line = [f"N={N}:"]
    for t in taus:
        Wt = np.minimum(W0, t * t * W1)
        Gt = weight_gram(H, Wt, dx)
        Gt = Gt + fourier_side(Gt, N)
        St = sampling_gram(Hl, Hm, np.minimum(wl(k0), t * t * wl(m)), np.minimum(wm(k0), t * t * wm(m)), N)
        A, B = St[sub], Gt[sub]
        w, V = sla.eigh((A + A.T) / 2, (B + B.T) / 2)
        c = V[:, 0]
        nrm = c @ c
        rx = np.sqrt(c @ X2[sub] @ c / nrm)
        rxi = np.sqrt(c @ fourier_side(X2, N)[sub] @ c / nrm)
        lev0 = (c @ S0[sub] @ c) / (c @ G0[sub] @ c)
        R = np.sqrt(max(t ** (-0.5) - 1, 0))
        line.append(f"tau={t:g}: c={w[0]:.4f} R={R:.2f} rms|x|={rx:.2f} rms|xi|={rxi:.2f} lev_k0={lev0:.3f}")
    print("\n   ".join(line), flush=True)
