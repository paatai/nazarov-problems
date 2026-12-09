"""Numerical: which fraction of sampled points of Omega lies in the certified cells (cover2 output files, coordinates
(Re k, Im k, log rho)), and in the explicit ideal-point set N_inf of Proposition C3; tabulated by fr and |m'|.
usage: python3 coverage.py nsamples file1 [file2 ...]"""
import sys
import numpy as np
from clib import sample_omega

n = int(sys.argv[1]); files = sys.argv[2:]
cells = []
for f in files:
    for line in open(f):
        s = line.split()
        if s[6] == 'certified' or s[6].isdigit():
            cells.append(list(map(float, s[:6])))
cells = np.array(cells) if cells else np.zeros((0, 6))
print("certified cells:", len(cells))
rng = np.random.default_rng(11)
S = sample_omega(rng, n)
inside = []; rows = []
for wc, rho, w0, fr in S:
    k = wc * rho ** 2; l = np.log(rho)
    hit = bool(len(cells)) and bool(np.any((cells[:, 0] <= k.real) & (k.real <= cells[:, 1]) & (cells[:, 2] <= k.imag) &
                                           (k.imag <= cells[:, 3]) & (cells[:, 4] <= l) & (l <= cells[:, 5])))
    lam = 1 / rho ** 2
    eps = lam / 8 + lam ** 2 / 4 + lam ** 3 * (np.sqrt(2 / (1 - lam / 2)) / 2 + 1) ** 2 * (0.25 + lam / (4 - 2 * lam))
    ninf = (rho >= np.sqrt(10)) and abs(k) <= 1 and (np.exp(-1j * np.pi / 3) * k).real < 0.25 - eps
    rows.append((abs(w0), np.degrees(np.angle(w0)), fr, rho, hit, ninf, np.degrees(np.angle(wc))))
R = np.array(rows, float)
print(f"fraction of {n} samples in certified cells: {R[:, 4].mean():.3f};  in N_inf (Prop. C3): {R[:, 5].mean():.4f}")
for lo, hi in [(0, .8), (.8, .9), (.9, .95), (.95, .98), (.98, 1.0)]:
    m = (R[:, 2] >= lo) & (R[:, 2] < hi)
    if m.any():
        print(f"fr in [{lo:.2f},{hi:.2f}): n={m.sum():5d}  certified fraction {R[m, 4].mean():.3f}")
for lo, hi in [(0, .5), (.5, .8), (.8, 1.0), (1.0, 1.2), (1.2, 1.65), (1.65, 2.7), (2.7, 1e9)]:
    m = (R[:, 3] >= lo) & (R[:, 3] < hi)
    if m.any():
        print(f"rho in [{lo},{hi}): n={m.sum():5d}  certified fraction {R[m, 4].mean():.3f}")
for lo, hi in [(0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, 1)]:
    m = (R[:, 0] >= lo) & (R[:, 0] < hi)
    if m.any():
        print(f"|m'| in [{lo},{hi}): n={m.sum():5d}  certified fraction {R[m, 4].mean():.3f}")
for lo, hi in [(0, 1), (1, 5), (5, 55), (55, 59), (59, 60)]:
    m = (R[:, 6] >= lo) & (R[:, 6] < hi)
    if m.any():
        print(f"arg wc in [{lo},{hi}) deg: n={m.sum():5d}  certified fraction {R[m, 4].mean():.3f}")
print("certified fraction by (fr, rho):  rows fr bins, columns rho bins [0,.8) [.8,1) [1,1.2) [1.2,1.65) [1.65,inf)")
for lo, hi in [(0, .8), (.8, .9), (.9, .95), (.95, .98), (.98, 1.0)]:
    row = []
    for a, b in [(0, .8), (.8, 1.0), (1.0, 1.2), (1.2, 1.65), (1.65, 1e9)]:
        m = (R[:, 2] >= lo) & (R[:, 2] < hi) & (R[:, 3] >= a) & (R[:, 3] < b)
        row.append(f"{R[m, 4].mean():.2f}({m.sum()})" if m.any() else "   -   ")
    print(f"fr [{lo:.2f},{hi:.2f}): " + "  ".join(row))
