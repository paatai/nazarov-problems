"""Numerical checks (Section 10, evidence only): Lemma 4.4(i), Lemma 6.1, the Oleinik bound
(Lemma 3.5), monotonicity of R (Proposition 5.1), for three data sets at r = 0.3.

Run: OMP_NUM_THREADS=2 python3 checks.py 2048 0.02 > checks_2048.txt
"""
import sys
import time
import numpy as np
from burgers import Solver, Phi, parts_RC, hr_seminorm_fourier, shift, wavenumbers

n = int(sys.argv[1]) if len(sys.argv) > 1 else 4096
nu = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01
r = 0.3
rng = np.random.default_rng(1)
x = np.arange(n) / n
k = wavenumbers(n)


def project(f):
    return np.fft.ifft(np.fft.fft(f) * (np.abs(k) < n / 3)).real


def rough_data(amp_inf, eps=0.05, kmax=None):
    kmax = kmax or n // 8
    fh = np.zeros(n, complex)
    ks = np.arange(1, kmax + 1)
    ph = rng.uniform(0, 2 * np.pi, kmax)
    fh[ks] = ks ** (-0.5 - r - eps) * np.exp(1j * ph)
    fh[-ks] = np.conj(fh[ks])
    f = np.fft.ifft(fh).real
    return project(f * amp_inf / np.max(np.abs(f)))


def ramps_data(amp):
    # several steep decreasing ramps (compressions) of different widths, plus gentle increases
    f = np.zeros(n)
    for c, w, a in [(0.15, 0.02, 1.0), (0.4, 0.004, 0.7), (0.62, 0.001, 0.5), (0.85, 0.01, 0.8)]:
        f += -a * np.tanh((x - c) / w)
    f -= f.mean()
    return project(amp * f / np.max(np.abs(f)))


cases = {
    "rough(A=5)": rough_data(5.0),
    "sine(A=5)": project(5 * np.sin(2 * np.pi * x)),
    "ramps(A=5)": ramps_data(5.0),
}
times = [0.0, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1]

# quadrature sanity check
f = cases["rough(A=5)"]
Cq, Rq = parts_RC(f, r)
print(f"[quadrature] R+C={Cq+Rq:.6e}  Fourier={hr_seminorm_fourier(f, r):.6e}")

for name, u0 in cases.items():
    t0 = time.time()
    dt = 0.15 / n / max(1.0, np.max(np.abs(u0)))
    sol = Solver(n, nu=nu, dt=dt)
    us = sol.run(u0, times)
    u0n = us[0]
    C0, R0 = parts_RC(u0n, r)
    S0 = hr_seminorm_fourier(u0n, r)
    print(f"\n=== {name}: n={n} nu={nu} dt={dt:.2e}  [u0]_r^2={S0:.4e} (R0={R0:.4e}, C0={C0:.4e})  ({time.time()-t0:.1f}s)")
    lams = np.array([0.05, 0.2, 0.5, 1.0, 2.0, 4.0])
    hs = np.concatenate([np.arange(1, 40) / n, np.geomspace(40 / n, 0.5, 30)])
    for t, ut in zip(times[1:], us[1:]):
        ux = np.fft.ifft(2j * np.pi * k * np.fft.fft(ut)).real
        ole = t * ux.max()
        # Lemma 4.4(i): Phi_{u(t)}(h,lam) <= Phi_{u0}(h+lam t, lam), both signs of h
        worst_gal = -np.inf
        for lam in lams:
            for h in np.concatenate([hs, -hs]):
                lhs = Phi(ut, h, lam)
                rhs = Phi(u0n, h + lam * t, lam)
                worst_gal = max(worst_gal, lhs - rhs)
        # Lemma 6.1 on u(t), with sigma = largest increment of u(t) over the step h
        worst_sub = -np.inf
        for lam in lams:
            for j in [1, 2, 5, 10]:
                h = j / n
                d = np.roll(ut, -j) - ut
                sigma = max(0.0, d.max())
                for N in [2, 4, 8]:
                    lhs = N * np.mean(np.maximum(ut - np.roll(ut, -j) - lam, 0))
                    rhs = np.mean(np.maximum(ut - np.roll(ut, -N * j) - (lam - (N - 1) * sigma), 0))
                    worst_sub = max(worst_sub, lhs - rhs)
        C, R = parts_RC(ut, r)
        S = hr_seminorm_fourier(ut, r)
        D = hr_seminorm_fourier(ut - u0n, r)
        print(f" t={t:.0e}: t*max u_x={ole:.4f}  Gal.max(LHS-RHS)={worst_gal:+.2e}  Sub.max(LHS-RHS)={worst_sub:+.2e}"
              f"  R/R0={R/R0:.4f}  C/C0={C/C0:.4f}  [u]^2/[u0]^2={S/S0:.4f}  [u-u0]^2/[u0]^2={D/S0:.3e}")
