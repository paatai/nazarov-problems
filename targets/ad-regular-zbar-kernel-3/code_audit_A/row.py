"""Curated by Paata Ivanisvili

Where the lower density bound is used in the proof of Theorem 2 (evidence only). Unit point masses at the integers (not AD-regular at small scales):
C = pi cot(pi z), u = pi cot(pi z) - 2 pi^2 i y / sin^2(pi z), t gamma(t) = pi t cot(pi t) - 1, poles at t = +-1, +-2, ...
Closed curves off the masses: (a) the period of lambda_t vanishes for all t that are not poles; (b) at the pole N = 1 the integral of e^{NC}dz vanishes;
(c) the integral of z e^{NC}dz does not vanish. So the step k = 1 of Proposition 3.4 fails here: the cell around a mass cannot be made small.
"""
import numpy as np
C = lambda z: np.pi / np.tan(np.pi * z)
u = lambda z: C(z) - 2j * np.pi ** 2 * z.imag / np.sin(np.pi * z) ** 2
n = 6000; th = np.arange(n) * 2 * np.pi / n
for c0, R, txt in ((0.05 + 0.02j, 0.37, "around 0"), (0.52, 0.8, "around 0 and 1")):
    z = c0 + R * np.exp(1j * th) * (1 + 0.15 * np.cos(2 * th)); dz = R * (1j * np.exp(1j * th) * (1 + 0.15 * np.cos(2 * th)) - 0.3 * np.exp(1j * th) * np.sin(2 * th)) * 2 * np.pi / n
    w = 0
    for t in (0.3, 0.7 + 0.4j, 1.5 - 0.2j, -2.4, 0.2 + 1.1j):
        g = (np.pi * t / np.tan(np.pi * t) - 1) / t; E = np.exp(t * C(z)); a, b = E * np.conj(dz), t * (u(z) - g) * E * dz
        w = max(w, abs(np.sum(a - b)) / np.sum(abs(a) + abs(b)))
    F = np.exp(C(z)); s = lambda k: abs(np.sum(z ** k * F * dz)) / np.sum(abs(z ** k * F * dz))
    print(f"curve {txt}: relative period of lambda_t at most {w:.1e}; moments of e^(NC), N = 1, k = 0, 1, 2: {s(0):.1e}, {s(1):.3f}, {s(2):.3f}")
