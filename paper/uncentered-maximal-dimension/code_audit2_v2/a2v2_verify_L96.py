"""Run the exact verifier of a2v2_verify.py on the inside certificate for V(96,12,1) (Section 5.7).

The holes are read from the mask stored in the certificate file, and the verifier's module constants
are reset for a 96 x 96 square before the run (same ranges as for V_*: P in [-(L+2), 2L+2]^2, m <= L+1).
Argument (optional): ../code/cert_inside_L96_g12_h1.txt
"""
import json
import sys

import numpy as np

import a2v2_verify as A

path = sys.argv[1] if len(sys.argv) > 1 else "../code/cert_inside_L96_g12_h1.txt"
A.L = 96
header, mask, wint, scale = A.parse(path)
holes = [tuple(int(v) for v in ij) for ij in np.argwhere(mask == 0)]
A.HOLES = holes
A.AREA_V = A.L * A.L - len(holes)
A.PLO, A.PHI = -(A.L + 2), 2 * A.L + 2
A.MMAX = A.L + 1
rep = A.run(path, "inside")
rep["holes"] = holes
print(json.dumps(rep, indent=1))
