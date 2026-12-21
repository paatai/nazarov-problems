# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of Theorem 3(b): A = (x-x0)^4 (times a positive factor),
x'_j = rho(j)(zeta e^{i th j}+c.c.) - rho(j)^2 sum_w b_w(zeta) e^{i w j}, rho(j) = (j+1)^{-1/4}.
H_A(x'^{(n)}) should stay bounded, while H_A of the uncorrected sequence and Q_A(x') grow like log n."""
import numpy as np
from numpy.polynomial import polynomial as P
from check_limit import cos_coeffs, H

for th, tau0 in ((1.0, 0.0), (2.3, 0.4), (np.pi / 2, np.pi / 4)):
    x0 = 2 * np.cos(th)
    A = np.array([1.0])
    for _ in range(4):
        A = P.polymul(A, [-x0, 1.0])
    A = P.polymul(A, [2.0, 0.3, 0.5])
    s = cos_coeffs(A)
    zeta = 0.5 * np.exp(1j * tau0)
    out, out0 = [], []
    for n in (4000, 16000, 64000, 256000):
        j = np.arange(2 * n)
        rho = (j + 1.0) ** -0.25
        X = 2 * np.real(rho * zeta * np.exp(1j * th * j))
        V = np.zeros(2 * n, complex)
        for w1, z1 in ((th, zeta), (-th, np.conj(zeta))):
            for w2, z2 in ((th, zeta), (-th, np.conj(zeta))):
                for sig in (0, np.pi):
                    k = (lambda u: 1 / np.tan(u / 2)) if sig == 0 else (lambda u: np.tan(u / 2))
                    V += rho ** 2 * k(w1) * k(w2) * z1 * z2 / 8 * np.exp(1j * (w1 + w2 + sig) * j)
        x = X + np.real(V)
        x[:200] = 0; X = X.copy(); X[:200] = 0
        out.append(H(x[0::2] / 2, x[1::2], s)); out0.append(H(X[0::2] / 2, X[1::2], s))
    print(f"theta={th:.4f}: corrected {np.round(out, 5)}   uncorrected {np.round(out0, 5)}")
