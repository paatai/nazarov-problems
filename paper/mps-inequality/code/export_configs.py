"""Convert the JSON configurations written by search.py, continuation.py and
littlewood.py into plain-text files under configs/.

Usage: python3 export_configs.py DIR
DIR must contain search_N{8,16,24}_g3.0.json, cont_N{32,48,64,96,128}.json and
littlewood_N{8,...,256}.json.

configs/mps_N{N}.txt : columns lambda_j, Re a_j, Im a_j  (lambda increasing)
configs/lw_N{N}.txt  : column lambda_j (all coefficients equal to 1)
"""
import json
import os
import sys

import numpy as np

MPS = {8: "search_N8_g3.0.json", 16: "search_N16_g3.0.json", 24: "search_N24_g3.0.json",
       32: "cont_N32.json", 48: "cont_N48.json", 64: "cont_N64.json", 96: "cont_N96.json",
       128: "cont_N128.json"}
LW = [8, 16, 32, 64, 128, 256]


def main(src):
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "configs")
    os.makedirs(out, exist_ok=True)
    for N, name in MPS.items():
        d = json.load(open(os.path.join(src, name)))
        lam = np.array(d["lam"], float)
        a = np.array(d["a_re"], float) + 1j * np.array(d["a_im"], float)
        o = np.argsort(lam)
        lam, a = lam[o] - lam[o][0], a[o]
        hdr = (f"N={N} source={name} reported_ratio={d['best_ratio']:.6f}\n"
               "lambda  Re(a)  Im(a)")
        np.savetxt(os.path.join(out, f"mps_N{N}.txt"), np.column_stack([lam, a.real, a.imag]),
                   fmt="%.12f", header=hdr)
    for N in LW:
        d = json.load(open(os.path.join(src, f"littlewood_N{N}.json")))
        lam = np.concatenate([[0.0], np.cumsum(np.array(d["gaps"], float))])
        hdr = f"N={N} source=littlewood_N{N}.json reported_value={d['value']:.6f}\nlambda"
        np.savetxt(os.path.join(out, f"lw_N{N}.txt"), lam, fmt="%.12f", header=hdr)


if __name__ == "__main__":
    main(sys.argv[1])
