"""Evidence for constructor_C.md, Section 7: symmetric alternating polynomials.

G(j) = prod_{l=-m}^{m-1} (j - n/2 - l - 1/2), degree 2m, changes sign between every two consecutive levels in [n/2-m, n/2+m].
For g(x) = G(#{i: x_i=-1}) report, under the uniform measure and under the weight |g|^p (p = 4):
  SS_unif = E[b_g]/n,  SS_p = E[|g|^p b_g]/(n E|g|^p),  AML_p(tau) = E[|g|^p N_tau]/(n E|g|^p),  LAP = ||Delta g||_p/(n ||g||_p),
  and the |g|^p-mass inside the alternation window.  Everything in log scale (no overflow).
Usage: python3 alternating.py n p m1,m2,...
"""
import sys
import math
import numpy as np

n = int(sys.argv[1]); p = float(sys.argv[2]); ms = [int(z) for z in sys.argv[3].split(',')]
j = np.arange(n + 1)
lw = np.array([math.lgamma(n + 1) - math.lgamma(t + 1) - math.lgamma(n - t + 1) - n * math.log(2) for t in j])
for m in ms:
    roots = n / 2 + np.arange(-m, m) + 0.5
    diff = j[:, None] - roots[None, :]
    lg = np.sum(np.log(np.abs(diff)), axis=1)
    sg = np.prod(np.sign(diff), axis=1)
    up = np.zeros(n + 1, bool); dn = np.zeros(n + 1, bool)
    up[:-1] = sg[:-1] * sg[1:] < 0; dn[1:] = sg[1:] * sg[:-1] < 0
    b = (n - j) * up + j * dn
    lmass = lw + p * lg; lmass -= lmass.max(); mass = np.exp(lmass); M = mass.sum()
    SSu = float(np.sum(np.exp(lw) * b) / n); SSp = float(np.sum(mass * b) / (n * M))
    rp = np.zeros(n + 1); rm = np.zeros(n + 1)
    rp[:-1] = sg[1:] * sg[:-1] * np.exp(lg[1:] - lg[:-1]); rm[1:] = sg[:-1] * sg[1:] * np.exp(lg[:-1] - lg[1:])
    aml = {}
    for tau in (0.3, 0.5):
        Ap = np.zeros(n + 1, bool); Am = np.zeros(n + 1, bool)
        Ap[:-1] = np.abs(1 + rp[:-1]) < tau * np.abs(1 - rp[:-1]); Am[1:] = np.abs(1 + rm[1:]) < tau * np.abs(1 - rm[1:])
        aml[tau] = float(np.sum(mass * ((n - j) * Ap + j * Am)) / (n * M))
    lap_ratio = (n - j * rm - (n - j) * rp) / 2.0
    LAP = float((np.sum(mass * np.abs(lap_ratio) ** p) / M) ** (1 / p) / n)
    win = (j >= n / 2 - m) & (j <= n / 2 + m)
    print(f"n={n} p={p:g} m={m} deg={2 * m}  SS_unif={SSu:.4f}  SS_p={SSp:.4f}  AML_p(0.3,0.5)=({aml[0.3]:.4f},{aml[0.5]:.4f})  "
          f"LAP={LAP:.4f}  |g|^p-mass in window={float(mass[win].sum() / M):.2e}", flush=True)
