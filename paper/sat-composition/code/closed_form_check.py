"""Checks for the outer family phi_w of outer_check.py (evidence only).
(1) closed form beta(e^{is}) = (w/2pi) I(s), I(s) = -4cos s - pi cos 2s - 2 sin 2s log|tan(pi/4 - s/2)|,
    against quadrature; (2) max of I on E0 is pi (endpoints); (3) sup_T |phi_w'| (NS Thm 3.4 needs < 1).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad

def I_quad(s):
    f = lambda tau: np.cos(tau) ** 2 / (1 - np.cos(tau - s))
    return quad(f, -np.pi / 2, np.pi / 2, limit=200)[0]

def I_closed(s):
    return -4 * np.cos(s) - np.pi * np.cos(2 * s) - 2 * np.sin(2 * s) * np.log(abs(np.tan(np.pi / 4 - s / 2)))

ss = np.linspace(np.pi / 2 + 1e-3, 3 * np.pi / 2 - 1e-3, 41)
err = max(abs(I_quad(s) - I_closed(s)) for s in ss)
print("max |I_quad - I_closed| on 41 points of E0: %.2e" % err)
sd = np.linspace(np.pi / 2 + 1e-6, 3 * np.pi / 2 - 1e-6, 200001)
Ic = I_closed(sd)
print("max I on E0 = %.6f (pi = %.6f), min I = %.6f (4-pi = %.6f)" % (Ic.max(), np.pi, Ic.min(), 4 - np.pi))

# sup |phi_w'| on T via FFT of chi: phi' = -w H' phi, H(z) = chi^(0) + 2 sum chi^(k) z^k
M = 2**20
t = 2 * np.pi * np.arange(M) / M
chi = np.where(np.cos(t) > 0, np.cos(t) ** 2, 0.0)
c = np.fft.fft(chi) / M
k = np.arange(M)
co = np.zeros(M, dtype=complex)
co[1:M // 2] = 2 * k[1:M // 2] * c[1:M // 2]        # z H'(z) = 2 sum k chi^(k) z^k
zH = np.fft.ifft(co) * M
H0 = np.zeros(M, dtype=complex); H0[0] = c[0]; H0[1:M // 2] = 2 * c[1:M // 2]
H = np.fft.ifft(H0) * M
for w in [1.0, 1.5, 2.0]:
    dphi = np.abs(w * zH * np.exp(-w * H))
    onE = dphi[np.cos(t) <= 0]
    print("w=%.1f: sup_T |phi'| = %.4f (at t=%.3f), sup_E |phi'| = %.4f, phi(0) = %.4f" %
          (w, dphi.max(), t[np.argmax(dphi)], onE.max(), np.exp(-w * c[0].real)))
