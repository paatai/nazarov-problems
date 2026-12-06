"""Growth of the Gagliardo seminorm for the equation (B) itself (Section 10, evidence only).

u_t + u u_x + Lambda u = 0 (nu = 0) with u0 = A sin(2 pi x), on two grids (default A = 7, n = 16384 and 32768).
At t = k ts/20, k = 20, ..., 30 (ts = 1/(2 pi A)), prints the relative spectral tail
max_{k >= n/4} |uhat(k)| / max_k |uhat(k)|, t max_x u_x and [u(t)]_r^2 / [u0]_r^2.

Run: OMP_NUM_THREADS=2 python3 inviscid.py > inviscid_A7.txt
     OMP_NUM_THREADS=2 python3 inviscid.py 10 8192 16384 > inviscid_A10.txt
"""
import sys
import numpy as np
from burgers import Solver, hr_seminorm_fourier, wavenumbers

A = float(sys.argv[1]) if len(sys.argv) > 1 else 7.0
grids = [int(s) for s in sys.argv[2:4]] if len(sys.argv) > 3 else [16384, 32768]
rs = [0.3, 0.4, 0.45, 0.48, 0.49]
ts = 1.0 / (2 * np.pi * A)
ks = np.arange(20, 31)
times = [0.0] + list(ks * ts / 20)

print(f"u0 = {A:g} sin(2 pi x), nu = 0; ts = 1/(2 pi A) = {ts:.6f}; times t = k ts/20, k = 20..30")
res = {}
for n in grids:
    x = np.arange(n) / n
    u0 = A * np.sin(2 * np.pi * x)
    dt = 0.15 / n / A
    us = Solver(n, nu=0.0, dt=dt).run(u0, times)
    S0 = {r: hr_seminorm_fourier(us[0], r) for r in rs}
    k = wavenumbers(n)
    rows = []
    for t, u in zip(times[1:], us[1:]):
        uh = np.abs(np.fft.rfft(u))
        tail = uh[n // 4:].max() / uh.max()
        ux = np.fft.ifft(2j * np.pi * k * np.fft.fft(u)).real
        rows.append((t / ts, tail, t * ux.max(), np.array([hr_seminorm_fourier(u, r) / S0[r] for r in rs])))
    res[n] = rows
    print(f"\nn={n}, dt={dt:.2e}")
    print("  t/ts    tail       t*max u_x   " + "  ".join(f"r={r:<5}" for r in rs))
    for tt, tail, tux, rat in rows:
        print(f"  {tt:4.2f}  {tail:9.2e}   {tux:8.4f}    " + "  ".join(f"{v:7.5f}" for v in rat))

print(f"\n|ratio(n={grids[1]}) - ratio(n={grids[0]})|, maximum over r, at each time:")
for (tt, tail_a, _, ra), (_, tail_b, _, rb) in zip(res[grids[0]], res[grids[1]]):
    print(f"  t/ts={tt:4.2f}: {np.max(np.abs(ra - rb)):.2e}")
