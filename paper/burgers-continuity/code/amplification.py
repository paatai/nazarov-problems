"""Growth of the Gagliardo seminorm along the flow (Section 10): max_t [u(t)]_r^2 / [u0]_r^2 for u0 = A sin(2 pi x).

Equation u_t + u u_x + Lambda u = nu u_xx (nu >= 0 keeps every property used in the proof).
[f]_r^2 is computed on the Fourier side, [f]_r^2 = c_r sum |k|^{2r} |fhat(k)|^2.
Two resolutions (n, nu) are compared; inviscid shock-formation time scale ts = 1/(2 pi A).

Run: OMP_NUM_THREADS=2 python3 amplification.py 10 8192:0.004 16384:0.002 > amplification_A10.txt
     OMP_NUM_THREADS=2 python3 amplification.py 40 16384:0.008 32768:0.004 > amplification_A40.txt
"""
import sys
import numpy as np
from burgers import Solver, hr_seminorm_fourier

A = float(sys.argv[1])
grids = [(int(a), float(b)) for a, b in (s.split(":") for s in sys.argv[2:4])]
rs = [0.1, 0.2, 0.3, 0.4, 0.45, 0.48]
ts = 1.0 / (2 * np.pi * A)
times = [0.0] + list(ts * np.linspace(0.125, 6.0, 48))

print(f"u0 = {A:g} sin(2 pi x); ts = 1/(2 pi A) = {ts:.5f}; {len(times)-1} sampling times in (0, 6 ts]")
results = []
for n, nu in grids:
    x = np.arange(n) / n
    u0 = A * np.sin(2 * np.pi * x)
    dt = 0.15 / n / A
    us = Solver(n, nu=nu, dt=dt).run(u0, times)
    S0 = {r: hr_seminorm_fourier(us[0], r) for r in rs}
    ratios = np.array([[hr_seminorm_fourier(u, r) / S0[r] for r in rs] for u in us])
    results.append(ratios)
    tail = np.abs(np.fft.rfft(us[int(np.argmax(ratios[:, -1]))]))
    print(f"\nn={n}, nu={nu}, dt={dt:.2e}; relative spectral tail |uhat(k)|, k>n/4, at the time of max (r=0.48):"
          f" {tail[n//4:].max()/tail.max():.2e}")
    print("   r      max_t [u(t)]^2/[u0]^2    at t/ts     ratio at t=6ts")
    for j, r in enumerate(rs):
        i = int(np.argmax(ratios[:, j]))
        print(f"   {r:<5}  {ratios[i, j]:12.4f}            {times[i]/ts:5.3f}       {ratios[-1, j]:.4f}")

a, b = results
print(f"\nmax over sampling times of |ratio(n={grids[1][0]}) - ratio(n={grids[0][0]})| for each r:",
      " ".join(f"{r}:{np.max(np.abs(a[:, j]-b[:, j])):.3e}" for j, r in enumerate(rs)))
