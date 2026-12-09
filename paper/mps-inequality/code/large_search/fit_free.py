"""Two-parameter fits r_N = r_inf + c X_N to the ratios of the free optima to the integer references
(N = 192, 256, 384, 512; the ratios are read from log_free.txt), for X_N = 1/log N, 1/sqrt(log N), loglog N/log N.
The last line refits 1/log N including the ratio 0.5680 at N = 128 (Table 1 and Section 8.2 of the paper).

usage: python3 fit_free.py > fit_free.txt
"""
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    Ns, rs = [], []
    for line in open(os.path.join(HERE, "log_free.txt")):
        m = re.match(r"free N=\s*(\d+) .* ratio=([0-9.]+)", line)
        if m:
            Ns.append(int(m.group(1)))
            rs.append(float(m.group(2)))
    Ns, rs = np.array(Ns, float), np.array(rs)
    models = [("1/logN", lambda n: 1 / np.log(n)), ("1/sqrt(logN)", lambda n: 1 / np.sqrt(np.log(n))),
              ("loglogN/logN", lambda n: np.log(np.log(n)) / np.log(n))]
    for name, X in models:
        c, r_inf = np.polyfit(X(Ns), rs, 1)
        res = np.abs(rs - (r_inf + c * X(Ns))).max()
        print("%s r_inf=%.4f slope=%.3f maxres=%.1e" % (name, r_inf, c, res))
    N2, r2 = np.concatenate([[128.0], Ns]), np.concatenate([[0.5680], rs])
    c, r_inf = np.polyfit(1 / np.log(N2), r2, 1)
    print("with N=128 (ratio 0.5680): 1/logN r_inf=%.4f maxres=%.1e" % (r_inf, np.abs(r2 - (r_inf + c / np.log(N2))).max()))
