# Curated by Paata Ivanisvili
# K(0,0)/n for E = [-1,3] and frequencies (2 pi/h) j with multiplicity 1 or 2 (basis e^{i lam t}, t e^{i lam t}).
import sys
import numpy as np
def moments(mu, a, b):
    m = np.where(mu == 0, 1.0, mu).astype(complex)
    im = 1j * m
    out = []
    for k in range(3):
        G = {0: lambda t: 1 / im, 1: lambda t: t / im - 1 / im ** 2, 2: lambda t: t * t / im - 2 * t / im ** 2 + 2 / im ** 3}[k]
        v = np.exp(im * b) * G(b) - np.exp(im * a) * G(a)
        out.append(np.where(mu == 0, (b ** (k + 1) - a ** (k + 1)) / (k + 1), v))
    return out
def K(k, h, mult, a=-1.0, b=3.0):
    lam = 2 * np.pi / h * np.arange(k)
    mu = lam[None, :] - lam[:, None]
    M0, M1, M2 = moments(mu, a, b)
    W = M0 if mult == 1 else np.block([[M0, M1], [M1, M2]])
    v = np.zeros(mult * k, complex); v[:k] = 1
    return (v @ np.linalg.solve(W, v)).real / (mult * k)
for h in [float(x) for x in sys.argv[1:]]:
    for k in (10, 20, 40, 80):
        print("h", h, "n", 2 * k, "multiplicity 2: %.4f" % K(k, h, 2), " progression: %.4f" % K(2 * k, h, 1), flush=True)
