# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of the quartic density of H_A on one resonant frequency.

x_j = eps*2*cos(theta j + tau0), A = (x-x0)^4 or (x-x0)^2 (x0 = 2cos theta), J periodic.
Predicted density per j at order eps^4:
   mult >= 4 :            (1/2) sum_w a(w) |b_w|^2
   double zero:  A_k/(4 sin^2 theta) + (1/2) sum_w a(w)|b_w|^2,   A_k = (1/2)A''(x0) 4 sin^2 theta
with b_w = -(1/8) sum kappa(w1)kappa(w2) zeta^{(w1)} zeta^{(w2)}, w = w1+w2+sigma, kappa=cot(./2) (sigma=0) or tan(./2) (sigma=pi).
"""
import numpy as np
from numpy.polynomial import polynomial as P
from check_limit import cos_coeffs
from check_cubic import H_per

M = 60
j = np.arange(2 * M)
for (m, tau0) in [(7, 0.0), (11, 0.3), (17, 1.0), (30, np.pi / 4), (30, 0.0), (23, 0.5)]:
    th = 2 * np.pi * m / (2 * M)
    x0 = 2 * np.cos(th)
    zeta = np.exp(1j * tau0)
    for mult in (2, 4):
        A = np.array([1.0])
        for _ in range(mult):
            A = P.polymul(A, [-x0, 1.0])
        A = P.polymul(A, [2.0, 0.3, 0.5])       # extra positive factor
        s = cos_coeffs(A)
        a = lambda f: P.polyval(2 * np.cos(f), A)
        freqs = {}
        for w1, z1 in ((th, zeta), (-th, np.conj(zeta))):
            for w2, z2 in ((th, zeta), (-th, np.conj(zeta))):
                for sig in (0, np.pi):
                    k = (lambda u: 1 / np.tan(u / 2)) if sig == 0 else (lambda u: np.tan(u / 2))
                    w = (w1 + w2 + sig) % (2 * np.pi)
                    key = round(w, 9) % round(2 * np.pi, 9)
                    freqs[key] = freqs.get(key, 0) - k(w1) * k(w2) * z1 * z2 / 8
        pred = 0.5 * sum(a(w) * abs(b) ** 2 for w, b in freqs.items())
        if mult == 2:
            pred += 0.5 * P.polyval(x0, P.polyder(A, 2))
        out = []
        for eps in (0.04, 0.02):
            f = lambda e: np.real(H_per((e * 2 * np.cos(th * j + tau0)).astype(complex), s)) / (2 * M)
            out.append((f(eps) + f(-eps)) / 2 / eps ** 4)
        rich = (4 * out[1] - out[0]) / 3
        print(f"theta={th:.4f} tau0={tau0:.3f} mult={mult}: numeric {rich:.7f}  predicted {pred:.7f}")
