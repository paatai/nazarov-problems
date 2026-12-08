"""Blind reconstruction B, check 5-6 (evidence only):
5. (Phi_lam - Phi_0)/lam^2 -> Psi_2 = -F^3/(6 q(psi)) for a non-Radon body.
6. 0 <= F - F(psi) <= C (F')^2 pointwise (ratio printed).
"""
import numpy as np
from checks import body, Phi_lam, coef, spec_deriv

h, r, x, phi, psi = body(coef)
for t in [0.3, 1.7]:
    ps = psi(t)
    X = x(np.array([t]))[0]
    Y = x(np.array([ps]))[0]
    F = X[0] * Y[1] - X[1] * Y[0]
    qpsi = r(np.array([ps]))[0] * h(np.array([ps]))[0] ** 3
    psi2 = -F**3 / (6 * qpsi)
    vals = []
    for lam in [0.1, 0.05, 0.025]:
        vals.append((Phi_lam(coef, lam, t) - F) / lam**2)
    print(f"theta={t}: (Phi_lam-Phi_0)/lam^2 =", ["%.6f" % v for v in vals], " Psi_2 = %.6f" % psi2)

N = 256
th = 2 * np.pi * np.arange(N) / N
ps = np.array([psi(t) for t in th])
X = x(th)
Y = x(ps)
F = X[:, 0] * Y[:, 1] - X[:, 1] * Y[:, 0]
F1 = spec_deriv(F, 1)
fh = np.fft.fft(F) / N
k = np.fft.fftfreq(N, d=1.0 / N)
Fpsi = np.real(np.exp(1j * np.outer(ps, k)) @ fh)
D = F - Fpsi
print("min(F - F(psi)) =", D.min(), "  max (F-F(psi))/(F')^2 =", np.max(D / np.maximum(F1**2, 1e-30)))
