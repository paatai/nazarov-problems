"""Scan of sup_T |phi_w'| for the outer family of constructor_A.md Example 6.5 (evidence only).
phi_w = exp(-w H), H the Herglotz integral of chi = cos^2 t on |t| < pi/2. On T, |phi_w'| = w |zH'| exp(-w chi).
NS Thm 3.4 needs sup |phi_w'| < 1; Cor. 6.2 gives SAT iff w <= 2. Prints sup on a w-grid and the crossing w*.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq

M = 2**20
t = 2 * np.pi * np.arange(M) / M
chi = np.where(np.cos(t) > 0, np.cos(t) ** 2, 0.0)
c = np.fft.fft(chi) / M
k = np.arange(M)
co = np.zeros(M, dtype=complex)
co[1:M // 2] = 2 * k[1:M // 2] * c[1:M // 2]
a = np.abs(np.fft.ifft(co) * M)


def sup_dphi(w):
    return np.max(w * a * np.exp(-w * chi))


for w in np.arange(1.0, 2.01, 0.1):
    print("w=%.1f: sup_T |phi_w'| = %.5f" % (w, sup_dphi(w)))
ws = brentq(lambda w: sup_dphi(w) - 1.0, 1.0, 1.5, xtol=1e-6)
print("crossing sup_T |phi_w'| = 1 at w* = %.4f" % ws)
