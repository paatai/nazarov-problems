"""Numerical spot checks of explicit constants in main.tex (paper audit 2)."""
import math

import numpy as np
from scipy import integrate

out = []

# Lemma 2.3: integral of |z|^{-4/3} over the disc of radius sqrt(2) equals 3*2^{1/3}*pi.
val, _ = integrate.quad(lambda r: 2 * math.pi * r ** (-1.0 / 3.0), 0, math.sqrt(2))
out.append(f"int_{{|z|<=sqrt2}} |z|^(-4/3) dz = {val:.10f}; 3*2^(1/3)*pi = {3 * 2 ** (1 / 3) * math.pi:.10f}")

# The same integral over the unit square, seen from its centre (largest case), is smaller.
f = lambda y, x: (x * x + y * y) ** (-2.0 / 3.0)
sq, _ = integrate.dblquad(f, 0, 0.5, 0, 0.5)
out.append(f"int over unit square from its centre = {4 * sq:.6f} (<= disc bound {val:.6f})")

# Lemma 2.3: Morrey constant C_M = 8*max(1, 2*(3*2^{1/3}*pi)^3).
cm = 8 * max(1.0, 2 * (3 * 2 ** (1 / 3) * math.pi) ** 3)
out.append(f"C_M = 8*max(1, 2*(3*2^(1/3)*pi)^3) = {cm:.4f}")

# Lemma 4.1: c_beta = int_{R^2} (1+|x|)^{-beta} dx = 2*pi/((beta-1)(beta-2)).
for beta in (2.5, 3.0, 4.0):
    num, _ = integrate.quad(lambda r: 2 * math.pi * r * (1 + r) ** (-beta), 0, np.inf)
    out.append(f"beta={beta}: int (1+|x|)^-beta = {num:.8f}; 2pi/((b-1)(b-2)) = {2 * math.pi / ((beta - 1) * (beta - 2)):.8f}")

# Bargmann-Fock: q = sqrt(2/pi) exp(-|x|^2) gives q*q(x) = exp(-|x|^2/2).
def conv(x1, x2):
    g = lambda y2, y1: (2 / math.pi) * math.exp(-(y1 ** 2 + y2 ** 2) - ((x1 - y1) ** 2 + (x2 - y2) ** 2))
    v, _ = integrate.dblquad(g, -8, 8, -8, 8)
    return v

for x in ((0.0, 0.0), (1.0, 0.0), (0.7, -1.3)):
    out.append(f"BF: (q*q)({x}) = {conv(*x):.10f}; exp(-|x|^2/2) = {math.exp(-(x[0] ** 2 + x[1] ** 2) / 2):.10f}")

# Proposition 1.2: Steiner bound for lattice unit boxes meeting S(R), S = unit square, R = 10.
R = 10
count = 0
for i in range(-2, R + 2):
    for j in range(-2, R + 2):
        if i + 1 >= 0 and i <= R and j + 1 >= 0 and j <= R:
            count += 1
bound = R * R + math.sqrt(2) * 4 * R + 2 * math.pi
out.append(f"Prop 1.2, S=[0,1]^2, R={R}: closed unit lattice boxes meeting S(R) = {count} <= vol+sqrt2*per+2pi = {bound:.3f}")

with open(__file__.replace("spot_checks.py", "spot_checks_output.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
print("\n".join(out))
