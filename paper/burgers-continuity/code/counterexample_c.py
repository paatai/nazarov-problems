"""Remark 3.3: the L^1-comparison fails with a constant c != 0, while the Galilean version holds.

Data v0 = cos(2 pi x), u0 = 1 + cos(2 pi x) + 0.1 sin(2 pi x), c = 1, equation u_t + u u_x + Lambda u = 0.
I(t) = int (u - v - c)_+ dx   (no boost; Remark 3.3 computes I'(0+) = 2c - 0.2 = 1.8 > 0),
J(t) = int (u(x,t) - v(x - c t, t) - c)_+ dx   (v(x - ct, t) + c is a solution; J is non-increasing by Lemma 3.2).

Run: OMP_NUM_THREADS=2 python3 counterexample_c.py > counterexample_c.txt
"""
import numpy as np
from burgers import Solver, wavenumbers

n = 1024
x = np.arange(n) / n
k = wavenumbers(n)
c = 1.0
v0 = np.cos(2 * np.pi * x)
u0 = 1.0 + np.cos(2 * np.pi * x) + 0.1 * np.sin(2 * np.pi * x)
times = [0.0, 2.5e-4, 5e-4, 1e-3, 2e-3, 5e-3, 1e-2, 2e-2, 5e-2]


def refine(f, m=16):
    """Trigonometric interpolation of f onto m*n points (for accurate integrals of positive parts)."""
    fh = np.fft.fft(f) / len(f)
    N = m * len(f)
    g = np.zeros(N, complex)
    half = len(f) // 2
    g[:half] = fh[:half]
    g[-half:] = fh[-half:]
    return np.real(np.fft.ifft(g) * N)


def shift(f, a):
    return np.real(np.fft.ifft(np.fft.fft(f) * np.exp(2j * np.pi * k * a)))


dt = 2e-5
us = Solver(n, nu=0.0, dt=dt).run(u0, times)
vs = Solver(n, nu=0.0, dt=dt).run(v0, times)

print(f"n={n}, dt={dt}, c={c};  I(t)=int(u-v-c)_+,  J(t)=int(u(x,t)-v(x-ct,t)-c)_+")
print("analytic: I'(0+) = -c*(v0(1/2)-v0(0)) - int_0^{1/2} Lambda(u0-v0) = 2c - 0.2 = 1.8")
print("     t        I(t)          (I(t)-I(0))/t     J(t)          J(t)-J(prev)")
I0 = J0 = Jprev = None
for t, u, v in zip(times, us, vs):
    I = np.mean(np.maximum(refine(u - v) - c, 0.0))
    J = np.mean(np.maximum(refine(u - shift(v, -c * t)) - c, 0.0))
    if I0 is None:
        I0, J0, Jprev = I, J, J
        print(f"  {t:8.2e}  {I:.8f}   {'':>16}  {J:.8f}")
        continue
    print(f"  {t:8.2e}  {I:.8f}   {(I - I0) / t:16.6f}  {J:.8f}   {J - Jprev:+.3e}")
    Jprev = J
print(f"exact I(0) = J(0) = int (0.1 sin 2 pi x)_+ dx = 0.1/pi = {0.1/np.pi:.8f}")
