"""Stress test (Section 10, evidence only): front formation from large smooth data; worst ratios
LHS/RHS in Lemma 4.4(i) and Lemma 6.1; C(u(t)) vs C(u0) and vs the bound of Theorem 7.1.

Run: OMP_NUM_THREADS=2 python3 checks2.py 8192 0.004 10 0.45 > checks2_8192.txt
"""
import sys
import numpy as np
from burgers import Solver, Phi, parts_RC, hr_seminorm_fourier, wavenumbers

n = int(sys.argv[1]); nu = float(sys.argv[2]); A = float(sys.argv[3]); r = float(sys.argv[4])
x = np.arange(n) / n
k = wavenumbers(n)
u0 = A * np.sin(2 * np.pi * x) + 0.3 * A * np.sin(6 * np.pi * x + 1.0)
u0 = np.fft.ifft(np.fft.fft(u0) * (np.abs(k) < n / 3)).real
ts = 1.0 / (2 * np.pi * A)  # rough inviscid shock-formation time scale
times = [0.0] + list(ts * np.array([0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0]))
dt = 0.15 / n / np.max(np.abs(u0))
us = Solver(n, nu=nu, dt=dt).run(u0, times)
u0 = us[0]
C0, R0 = parts_RC(u0, r)
S0 = hr_seminorm_fourier(u0, r)
print(f"n={n} nu={nu} A={A} r={r} dt={dt:.2e}; [u0]^2={S0:.4e} R0+C0={R0+C0:.4e} (C0={C0:.4e})")

# data functional g(k, mu) on a k-grid (k = j/n, j=1..n-1), periodic in k
js = np.arange(1, n)
D = np.array([u0 - np.roll(u0, -j) for j in js[:: max(1, n // 2048)]])  # subsampled k-grid for g
kg = js[:: max(1, n // 2048)] / n


def err_integral(level_fn, t):
    # int_0^inf k^{-1-2r} g(k, level(k)) dk, summing periods m = 0..20 (terms vanish quickly)
    tot = 0.0
    dk = kg[1] - kg[0]
    for m in range(21):
        kk = kg + m
        lev = level_fn(kk, t)
        vals = np.array([np.mean(np.where(Dj > lv, Dj ** 2, 0.0)) for Dj, lv in zip(D, lev)])
        tot += np.sum(kk ** (-1 - 2 * r) * vals) * dk
    return tot


theta = 0.5
for t, ut in zip(times[1:], us[1:]):
    ux = np.fft.ifft(2j * np.pi * k * np.fft.fft(ut)).real
    worst_gal = 0.0
    for lam in [0.1 * A, 0.3 * A, 0.6 * A, 1.0 * A, 1.5 * A]:
        for h in np.concatenate([np.arange(1, 30) / n, np.geomspace(30 / n, 0.5, 25)]):
            for s in (1, -1):
                lhs, rhs = Phi(ut, s * h, lam), Phi(u0, s * h + lam * t, lam)
                if rhs > 1e-10:
                    worst_gal = max(worst_gal, lhs / rhs)
                elif lhs > 1e-9:
                    worst_gal = np.inf
    worst_sub = 0.0
    for lam in [0.1 * A, 0.3 * A, 0.6 * A, 1.0 * A]:
        for j in [1, 3, 10, 30]:
            d = np.roll(ut, -j) - ut
            sigma = max(0.0, d.max())
            for N in [2, 4, 16]:
                lhs = N * np.mean(np.maximum(ut - np.roll(ut, -j) - lam, 0))
                rhs = np.mean(np.maximum(ut - np.roll(ut, -N * j) - (lam - (N - 1) * sigma), 0))
                if rhs > 1e-12:
                    worst_sub = max(worst_sub, lhs / rhs)
    C, R = parts_RC(ut, r)
    S = hr_seminorm_fourier(ut, r)
    line = (f"t/ts={t/ts:4.2f}: t*max u_x={t*ux.max():.3f}  max ratio L4.4(i)={worst_gal:.4f}  max ratio L6.1={worst_sub:.4f}"
            f"  R/R0={R/R0:.4f}  C/C0={C/C0:.4f}  [u]^2/[u0]^2={S/S0:.4f}")
    for M in [1.0, 4.0]:
        A1 = (1 + theta) ** (1 + 2 * r) / (theta ** (2 * r) * (1 - theta) * (1 - 2 * r))
        A2 = (M + 1) ** (2 + 2 * r) / ((1 + theta) * theta ** (1 + 2 * r))
        e1 = err_integral(lambda kk, tt: (1 - theta) * kk / ((1 + theta) * tt), t)
        e2 = err_integral(lambda kk, tt: kk / ((M + 1) * tt), t)
        bound = (1 + 1 / M) ** (1 + 2 * r) * C0 + A1 * e1 + A2 * e2
        line += f"  | M={M:g}: Thm7.1 bound/C0={bound/C0:.3f} (err1={A1*e1/C0:.3f}, err2={A2*e2/C0:.3f})"
    print(line, flush=True)
