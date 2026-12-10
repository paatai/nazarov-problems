"""[numerical check of the Rolle step of Theorem C1]
For f continuous on [0,1] with J_k(1) = 0, J_k(s) = int_0^s f(z)(s^2-z^2)^(k-1) dz, k = 1, 2, 3:
    S^-_(0,1)(f) >= S^-_(0,1)(J_k) + 1   unless f == 0.
Random f = polynomial with random simple roots, projected so that J_k(1) = int f (1-z^2)^(k-1) = 0
(projection: f <- f - c * w with w a fixed positive weight; this keeps f continuous).
Run: nice -n 10 python3 test_rolle.py   (writes test_rolle.txt)
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(7)
xg, wg = leggauss(200)


def S(v, tol=1e-13):
    s = np.sign(np.where(np.abs(v) < tol, 0, v)); s = s[s != 0]
    return int(np.sum(s[1:] != s[:-1])) if len(s) else 0


out = []
sg = np.linspace(0, 1, 2001)[1:-1]
for k in (1, 2, 3):
    viol = 0; tight = 0; hist = {}
    for trial in range(300):
        roots = np.sort(rng.uniform(0, 1, rng.integers(0, 7)))
        amp = rng.uniform(0.5, 2.0)
        f0 = lambda z: amp * np.prod(z[..., None] - roots, -1) * np.exp(np.sin(3 * z + trial))
        w = lambda z: 1.0 + 0 * z
        zq = 0.5 * (xg + 1); wq = 0.5 * wg
        c = np.sum(wq * f0(zq) * (1 - zq ** 2) ** (k - 1)) / np.sum(wq * w(zq) * (1 - zq ** 2) ** (k - 1))
        f = lambda z: f0(z) - c * w(z)
        J = np.array([np.sum(0.5 * s * wg * f(0.5 * s * (xg + 1)) * (s ** 2 - (0.5 * s * (xg + 1)) ** 2) ** (k - 1))
                      for s in sg])
        J1 = np.sum(wq * f(zq) * (1 - zq ** 2) ** (k - 1))
        Sf, SJ = S(f(sg)), S(J, tol=1e-14)
        hist[(SJ, Sf)] = hist.get((SJ, Sf), 0) + 1
        if Sf < SJ + 1:
            viol += 1
        tight += Sf == SJ + 1
    s = (f"k={k} (n={2*k+2}): 300 random f with J_k(1)=0 (|J_k(1)| <= 1e-13): violations of S(f) >= S(J_k)+1: {viol}; "
         f"equality S(f) = S(J_k)+1 in {tight} cases; (S(J_k), S(f)) histogram: {dict(sorted(hist.items()))}")
    out.append(s); print(s, flush=True)
open("test_rolle.txt", "w").write("\n".join(out) + "\n")
