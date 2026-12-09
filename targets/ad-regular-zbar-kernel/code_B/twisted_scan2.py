"""Two-parameter family H7(alpha, beta): hexagon maps rotated by alpha, centre map rotated by beta, all ratio 1/7.
(alpha, beta) -> (alpha + pi/3, beta + pi/3) and (alpha, beta) -> (-alpha, -beta) give similar attractors
(skew-shift lemma, constructor_B.md Lemma 7.1), so alpha in [0, pi/6] and beta in [0, 2pi) is a fundamental domain.
Coarse grid at levels L = 3, 4 with Richardson extrapolation (factor 1/7); then the minimiser is refined at L = 5.
Output: twisted_scan2.txt
"""
import numpy as np
from ssc_tools import J_ratio, richardson
from twisted_scan import family2

rho = 1.0 / 7
lines = ["H7(alpha, beta): ratio J_K/J_C, Richardson from L=3,4 (factor 1/7)",
         "alpha/pi  beta/pi   ratio"]
best = (np.inf, None)
for al in np.linspace(0, np.pi / 6, 5):
    for be in np.arange(24) * np.pi / 12:
        res = J_ratio(family2(al, be), 4)
        jk = [r[2][0] for r in res]
        jc = [r[2][1] for r in res]
        q = richardson(jk, rho) / richardson(jc, rho)
        lines.append("%7.4f  %7.4f  %8.5f" % (al / np.pi, be / np.pi, q))
        if q < best[0]:
            best = (q, (al, be))
q, (al, be) = best
res = J_ratio(family2(al, be), 5)
jk = [r[2][0] for r in res]
jc = [r[2][1] for r in res]
lines.append("grid minimum %.5f at alpha/pi=%.4f beta/pi=%.4f; refined L=5: ratio(L=5)=%.5f, extrapolated %.5f"
             % (q, al / np.pi, be / np.pi, jk[-1] / jc[-1], richardson(jk, rho) / richardson(jc, rho)))
for extra in [(np.pi / 6, np.sqrt(2)), (1.0, np.pi * (3 - np.sqrt(5)))]:
    res = J_ratio(family2(*extra), 5)
    jk = [r[2][0] for r in res]
    jc = [r[2][1] for r in res]
    lines.append("irrational test alpha=%.5f beta=%.5f: extrapolated ratio %.5f"
                 % (extra[0], extra[1], richardson(jk, rho) / richardson(jc, rho)))
open('twisted_scan2.txt', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines[-3:]))
