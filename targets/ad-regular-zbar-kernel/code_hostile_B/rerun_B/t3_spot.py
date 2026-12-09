"""Reproduce two rows of code_B/twisted_scan_T3.txt (alpha = 0 and alpha = (3 - sqrt5) pi, L = 8) with B's own tools."""
import numpy as np
from twisted_scan import family
from ssc_tools import J_ratio, richardson

lines = []
for al in (0.0, (3 - np.sqrt(5)) * np.pi):
    res = J_ratio(family('T3', al), 8)
    jk = [r[2][0] for r in res]
    jc = [r[2][1] for r in res]
    lines.append("alpha/pi=%.5f J_K(7)=%.6f J_K(8)=%.6f J_C(8)=%.6f ratio(8)=%.5f extrap=%.5f"
                 % (al / np.pi, jk[-2], jk[-1], jc[-1], jk[-1] / jc[-1], richardson(jk, 1 / 3) / richardson(jc, 1 / 3)))
    print(lines[-1], flush=True)
open("t3_spot.txt", "w").write("\n".join(lines) + "\n")
