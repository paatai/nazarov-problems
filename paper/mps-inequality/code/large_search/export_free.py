"""Write the free optima of the continuation to N = 512 as plain text (configs/free_N*.txt).

The input is the JSON output out_free.json of dense_C.py (mode "free"), which is not stored with the paper.
Each output line is lambda_j, Re a_j, Im a_j, with lambda_1 = 0 and lambda_{j+1} - lambda_j the optimized gaps.

usage: python3 export_free.py path/to/out_free.json
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    for key in sorted(d, key=lambda k: d[k]["N"]):
        r = d[key]
        lam = np.concatenate([[0.0], np.cumsum(r["gaps"])])
        with open(os.path.join(HERE, "configs", "%s.txt" % key), "w") as fh:
            fh.write("# N=%d source=out_free.json reported_rho=%.6f\n" % (r["N"], r["rho"]))
            fh.write("# lambda  Re(a)  Im(a)\n")
            for x, u, v in zip(lam, r["a_re"], r["a_im"]):
                fh.write("%.12f %.12f %.12f\n" % (x, u, v))
        print(key, len(lam))
