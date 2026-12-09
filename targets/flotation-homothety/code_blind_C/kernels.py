"""Lemma S (stability of r h^3 = const off the modes 0, +-2): sup-norm operator bounds.

T = (d^2 + 4)^{-1} on pi-periodic functions, restricted to the modes |k| >= 4 (zero on k = 0, +-2).
Kernel (normalised convolution (1/2pi) int K(theta - theta') f(theta') dtheta'):
    K_T(theta) = g(2 theta),  g(phi) = -1/4 - cos(phi)/8 + (pi - phi) sin(phi)/4,  phi in [0, 2 pi].
N0 = ||T||_{oo->oo}     = (1/2pi) int_0^{2pi} |g|,
N1 = ||T'||_{oo->oo}   <= (1/2pi) int_0^{2pi} |2 g'|,          2 g' = -sin(phi)/4 + (pi - phi) cos(phi)/2,
N2 = ||T''||_{oo->oo}  <= 1 + (1/2pi) int_0^{2pi} |4 g''|,     4 g'' = -(3/2) cos(phi) - (pi - phi) sin(phi).
Part 1: rigorous upper bounds (interval arithmetic, cell sums).  Part 2: numerical check of the kernel formula.
"""
import numpy as np
from mpmath import iv
from ia import I, hi, sup_abs_integral

pi = iv.pi
g = lambda p: -I(1) / 4 - iv.cos(p) / 8 + (pi - p) * iv.sin(p) / 4
g1 = lambda p: -iv.sin(p) / 4 + (pi - p) * iv.cos(p) / 2
g2 = lambda p: -I(3) / 2 * iv.cos(p) - (pi - p) * iv.sin(p)

n = 6000
N0 = sup_abs_integral(g, 0, 2 * pi, n) / (2 * pi)
N1 = sup_abs_integral(g1, 0, 2 * pi, n) / (2 * pi)
N2 = 1 + sup_abs_integral(g2, 0, 2 * pi, n) / (2 * pi)
print(f"rigorous upper bounds ({n} cells): N0 <= {hi(N0):.6f}, N1 <= {hi(N1):.6f}, N2 <= {hi(N2):.6f}")
Ntot = N0 + N1 + N2
print(f"N0 + N1 + N2 <= {hi(Ntot):.6f}")

# numerical check: kernel formula vs. truncated Fourier series, and operator norms by quadrature
phi = np.linspace(0, 2 * np.pi, 200001)
gn = -0.25 - np.cos(phi) / 8 + (np.pi - phi) * np.sin(phi) / 4
ser = np.zeros_like(phi)
for j in range(2, 4000):
    ser += -2 * np.cos(j * phi) / (4 * (j * j - 1))   # sum_{|j|>=2} e^{i j phi}/(4 - 4 j^2)
print("max |g - Fourier series| (j < 4000):", np.max(np.abs(gn - ser)))
print("numerical: N0 ~ %.6f, N1 ~ %.6f, N2 ~ %.6f" % (
    np.trapezoid(np.abs(gn), phi) / (2 * np.pi),
    np.trapezoid(np.abs(-np.sin(phi) / 4 + (np.pi - phi) * np.cos(phi) / 2), phi) / (2 * np.pi),
    1 + np.trapezoid(np.abs(-1.5 * np.cos(phi) - (np.pi - phi) * np.sin(phi)), phi) / (2 * np.pi)))
# single-mode ratios (lower bounds for the true constant): d2/||(4 + d^2) v|| for v = cos(k theta)
for k in [4, 6, 8]:
    print(f"mode k={k}: (1+k+k^2)/(k^2-4) = {(1 + k + k * k) / (k * k - 4):.4f}")
