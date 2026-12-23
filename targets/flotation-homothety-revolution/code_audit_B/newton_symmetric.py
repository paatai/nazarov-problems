# Curated by Paata Ivanisvili
# Search for non-elliptic origin-symmetric solutions of K_delta = lambda K, far from the disc.
# Unknown: even Fourier modes 4..2N of h (mean 1, second harmonics 0: this normalisation is reached by GL(2)).
# Equation: the cap area at the level lambda*h(phi) does not depend on phi.  Damped Gauss-Newton with exact Jacobian.
import sys
import time
import numpy as np
from common import Body, gauss_newton

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
RUNS = int(sys.argv[2]) if len(sys.argv) > 2 else 12
N = 16
KS = np.arange(4, 2 * N + 1, 2).astype(float)
nk = len(KS)
PHI = np.pi * np.arange(160) / 160
q = np.linspace(0, np.pi, 721)


def random_start(kind):
    """returns a body with R > 0, often far from every ellipse."""
    p = np.pi * np.arange(512) / 512
    if kind == 0:      # random positive radius of curvature
        g = np.zeros_like(p)
        for k in range(1, 7):
            g += (rng.normal() * np.cos(2 * k * p) + rng.normal() * np.sin(2 * k * p)) / k ** 0.5
        R = np.exp(rng.uniform(0.8, 2.0) * g / np.abs(g).max())
    elif kind == 1:    # smoothed polygon with 2m sides of different lengths
        R = 0.05 * np.ones_like(p)
        for ang in np.sort(rng.uniform(0, np.pi, rng.integers(2, 6))):
            R += rng.uniform(0.5, 1.5) * np.exp(6.0 * (np.cos(2 * (p - ang)) - 1)) * 6 ** 0.5
    else:              # smoothed regular 2m-gon
        m = rng.integers(2, 6)
        R = 0.03 + np.exp(rng.uniform(1, 5) * (np.cos(2 * m * p) - 1))
    F = np.fft.rfft(R / R.mean()) / 512
    idx = (KS / 2).astype(int)
    x = np.concatenate([2 * F.real[idx] / (1 - KS ** 2), -2 * F.imag[idx] / (1 - KS ** 2)])
    while Body(KS, x[:nk], x[nk:]).R(q).min() < 0.02:
        x = 0.93 * x
    return x


t0 = time.time()
tot = conv_tot = 0
for lam in (0.95, 0.85, 0.7, 0.55, 0.4, 0.25, 0.12, 0.06):
    conv, worst, amps, bad = 0, 0.0, [], []
    for run in range(RUNS):
        x = random_start(run % 3)
        amps.append(np.abs(Body(KS, x[:nk], x[nk:]).h(q) - 1).max())
        x, r, amp, mr = gauss_newton(x, lam, KS, PHI)
        if r < 1e-9:
            conv += 1
            worst = max(worst, amp)
        else:
            bad.append((r, mr))
    tot += RUNS
    conv_tot += conv
    s = f"; not converged {len(bad)}: residuals >= {min(b[0] for b in bad):.1e}, min R <= {max(b[1] for b in bad):.4f}" if bad else ""
    print(f"lambda={lam:5.2f} runs={RUNS} start max|h-1| in [{min(amps):.3f},{max(amps):.3f}] converged={conv} "
          f"largest max|h-1| of a limit={worst:.1e}{s}  t={time.time()-t0:.0f}s", flush=True)
print(f"total {tot}, converged {conv_tot}, all converged runs end at the disc")
