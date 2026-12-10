"""Checks of R1 (a)-(c) and of the exact N''' formula of R2 against spectral derivatives."""
import numpy as np
from geomE import Body, Phi, Phiprime_R1, Nprime_R1, N, N3_exact, spec_deriv

rng = np.random.default_rng(1)
ks = np.arange(2, 24, 2)
cs = rng.normal(size=len(ks)) / ks ** 3 * 0.004
ss = rng.normal(size=len(ks)) / ks ** 3 * 0.004
B = Body(ks, cs, ss)
a, d = B.dnorms()
print("test body: a =", ["%.3e" % x for x in a], " d3 = %.3e" % d[3])

M = 512
th = np.arange(M) * 2 * np.pi / M
# (a),(b)
for u in (0.0, 0.17, 0.39):
    be = B.beta_plus(th, u)
    R = (1 + B.fd(be, 0)) ** 2 + B.fd(be, 1) ** 2
    bb = B.b(th, u)
    print("R1(a) u=%.2f: max|R(beta+) - u^2 - b^2| = %.2e" % (u, np.max(np.abs(R - u * u - bb * bb))))
for lam in (0.4, 0.1, 0.02):
    ph = Phi(B, th, lam)
    dph = spec_deriv(ph, 1, kcut=120)
    form = Phiprime_R1(B, th, lam)
    print("R1(c) lam=%.2f: max|Phi' (spectral) - formula| = %.2e  (max|Phi'| = %.2e)"
          % (lam, np.max(np.abs(dph - form)), np.max(np.abs(form))))
    # N''' : spectral from N, spectral from N' (R1), exact formula
    n = N(B, th, lam)
    n3a = spec_deriv(n, 3, kcut=150)
    npr = Nprime_R1(B, th, lam)
    n3b = spec_deriv(npr, 2, kcut=150)
    n3c = N3_exact(B, th, lam)
    print("   N''': max|exact| = %.3e, |exact - spec(N)| = %.2e, |exact - spec(N' via R1)| = %.2e"
          % (np.max(np.abs(n3c)), np.max(np.abs(n3c - n3a)), np.max(np.abs(n3c - n3b))))
