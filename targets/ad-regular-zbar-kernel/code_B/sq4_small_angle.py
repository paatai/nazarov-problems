"""Four-corner set with a small irrational common rotation alpha (infinite linear group): J_K/J_C at L <= 7.
Output: sq4_small_angle.txt"""
import numpy as np
from ssc_tools import J_ratio, richardson
from twisted_scan import family

lines = ["Sq4, ratio 1/4, common rotation alpha (irrational multiples of pi); Richardson factor 1/4"]
for al in [0.01 * np.sqrt(2), 0.05 * np.sqrt(2), 0.1 * np.sqrt(3)]:
    res = J_ratio(family('Sq4', al), 7)
    jk = [r[2][0] for r in res]
    jc = [r[2][1] for r in res]
    lines.append("alpha=%.6f rad: J_K(L=7)=%.6f J_C(L=7)=%.6f ratio(L=7)=%.5f extrapolated=%.5f"
                 % (al, jk[-1], jc[-1], jk[-1] / jc[-1], richardson(jk, 0.25) / richardson(jc, 0.25)))
    print(lines[-1], flush=True)
open('sq4_small_angle.txt', 'w').write('\n'.join(lines) + '\n')
