"""Weighted masses used in the proof of Lemma S (evidence for the constants; the proof needs only crude bounds).
beta_hat(x) = (sin(pi x/8)/(pi x/8))^2.  For L = 2^14 computes
  m1 = (1/L) sum_{0 <= j < 4L} beta_hat(j/L)^2        (one-sided central mass, ~ int_0^4 beta_hat^2)
  tot = (1/L) sum_{|j| < 4L} beta_hat(j/L)^2
  quadrant mass in the central box  = m1^2,  half-plane mass ~ tot^2/2,
  tail = (1/L) sum_{|j| >= 10L} beta_hat(j/L)^2,
  max relative variation of beta_hat^2 over intervals of length 1/K0 = 1e-4 inside [0,4].
Usage: python3 lemma_s_masses.py
"""
import numpy as np
def bh(x):
    y = np.pi * np.asarray(x, float) / 8
    out = np.ones_like(y); nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out
L = 2 ** 14
j = np.arange(0, 4 * L)
m1 = (bh(j / L) ** 2).sum() / L
jj = np.arange(-4 * L + 1, 4 * L)
tot = (bh(jj / L) ** 2).sum() / L
jt = np.arange(10 * L, 400 * L)
tail = 2 * (bh(jt / L) ** 2).sum() / L
x = np.linspace(0, 4, 40001)
v = bh(x) ** 2
rel = np.max(np.abs(np.diff(v)) / v[1:]) * (1e-4 / (x[1] - x[0]))
print("one-sided central mass m1 = %.4f (int_0^4 beta_hat^2)" % m1)
print("quadrant central mass m1^2 = %.4f, half-plane central mass ~ tot^2/2 = %.4f" % (m1 ** 2, tot ** 2 / 2))
print("tail beyond 10L (one coordinate, both sides, up to 400L) = %.2e" % tail)
print("max relative variation of beta_hat^2 over a box side 1e-4 in [0,4] = %.2e" % rel)
