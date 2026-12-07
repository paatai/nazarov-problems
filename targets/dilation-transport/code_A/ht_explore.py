"""Explore the (H_T) obstruction: Bourgain-Bobkov segment constraints only, boundary gap (S1).
Dense constraints: every grid edge x in C gives a constraint; also check stability under refinement."""
import numpy as np
from lp_gaps import Config, s1_HT, s1_true, chi, phi, density_from_profile, random_profile

rng = np.random.default_rng(1)
N, L = 600, 1.0
best = None
for trial in range(240):
    k = rng.choice([-2.0, -1.0, -0.5, 0.0, 0.3, 0.6, 0.9])
    d = rng.choice([0.2, 0.4, 0.6, 0.8])
    xc = np.linspace(L / (2 * N), L - L / (2 * N), N)
    prof = random_profile(xc, k, rng, L)
    p = density_from_profile(prof, k)
    cfg = Config(p, L)
    i0 = int(rng.integers(N // 10, 9 * N // 10))
    # consume rng exactly as in lp_gaps main loop
    ia = int(rng.integers(N // 10, N // 2))
    ib = int(rng.integers(ia + N // 20, 9 * N // 10))
    if trial == 124:
        best = (k, d, prof, i0)
k, d, prof, i0 = best
print("k,d,i0 =", k, d, i0)
for N2 in [600, 1200, 2400]:
    xc = np.linspace(L / (2 * N2), L - L / (2 * N2), N2)
    prof2 = np.interp(xc, np.linspace(L / (2 * N), L - L / (2 * N), N), prof)
    cfg = Config(density_from_profile(prof2, k), L)
    j0 = i0 * N2 // N
    vh, t, g = s1_HT(cfg, j0, k, d, nx=2 * N2)
    vt, _, gt = s1_true(cfg, j0, k, d)
    print(f"N={N2}: HT-LP={vh:.6f}  true-LP={vt:.6f}  chi={t:.6f}  ratio HT/chi={vh/t:.4f}")
x0 = cfg.edges[j0]
p = cfg.w / cfg.h
imode = np.argmax(p)
print("x0 =", x0, " mode at", cfg.xc[imode], " s =", 1 - cfg.F[j0])
# describe optimizer g on J
J = cfg.xc[:j0]
nz = g > 1e-6
print("support of HT optimizer: from", J[nz].min(), "to", J[nz].max())
blocks = []
cur = None
for xi, gi in zip(J, g):
    if gi > 0.999:
        if cur is None:
            cur = [xi, xi]
        else:
            cur[1] = xi
    else:
        if cur is not None:
            blocks.append(cur)
            cur = None
if cur is not None:
    blocks.append(cur)
print("solid blocks (g=1):", [(round(a, 4), round(b, 4)) for a, b in blocks][:10])
frac = g[(g > 1e-6) & (g < 0.999)]
print("number of fractional cells:", len(frac))
np.savetxt("ht_worst_density.txt", np.c_[cfg.xc, p], fmt="%.6e", header=f"k={k} d={d} x0={x0}")
