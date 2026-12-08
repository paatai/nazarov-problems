"""Hostile audit: numerical test of F7 (holomorphic dependence of log(H_z^b(1)/H_z^b(0)) on b) and of the
Schwarz-lemma step of Theorem 5, for mu = b nu_N chi (same solver as fft_beltrami.py).

f(b) := log(H_z^b(1)/H_z^b(0)) on the circle b = beta e^{i gamma_j}, j < J. If f is holomorphic in b with f(0)=0,
its Fourier coefficients c_m (in gamma) vanish for m <= 0 (up to aliasing c_{m+J}), and c_1/beta ~ f'(0) =
1 - H_N - 1/N + 1/(N-1) (Theorem 4 + Prop 4.3). Theorem 5 step: max_gamma |Re f| >= (pi beta/4) |f'(0)|.
Evidence only.
"""
import sys
import numpy as np
from fft_beltrami import solve

N = int(sys.argv[1]) if len(sys.argv) > 1 else 16
beta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
J = int(sys.argv[3]) if len(sys.argv) > 3 else 8
HN = sum(1.0 / j for j in range(1, N + 1))
fp = 1 - HN - 1.0 / N + 1.0 / (N - 1)
vals = []
lines = []
for j in range(J):
    g = 2 * np.pi * j / J
    b = beta * np.exp(1j * g)
    hz0, hz1, it, err = solve(N, b, Lb=8.0, n=2048)
    f = np.log(hz1 / hz0)
    vals.append(f)
    lines.append(f"gamma={g:.4f}: f={f.real:+.5f}{f.imag:+.5f}i  (it={it}, err={err:.1e})")
    print(lines[-1], flush=True)
vals = np.array(vals)
c = np.fft.fft(vals) / J          # c[m] = (1/J) sum_j f_j e^{-i m gamma_j}
lines.append(f"N={N}, beta={beta}, J={J}; f'(0) (first order, exact) = {fp:+.5f}")
for m in range(-(J // 2) + 1, J // 2 + 1):
    lines.append(f"  c_{m:+d} = {c[m % J].real:+.5f}{c[m % J].imag:+.5f}i")
lines.append(f"  c_1/beta = {(c[1] / beta).real:+.5f}{(c[1] / beta).imag:+.5f}i   vs f'(0) = {fp:+.5f}")
lines.append(f"  max|Re f| on circle = {np.max(np.abs(vals.real)):.4f}  >= (pi beta/4)|f'(0)| = {np.pi*beta/4*abs(fp):.4f} ?")
txt = "\n".join(lines)
print(txt)
with open(f"out_fft_holo_N{N}_b{beta}.txt", "w") as fh:
    fh.write(txt + "\n")
