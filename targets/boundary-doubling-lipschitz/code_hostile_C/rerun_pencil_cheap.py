"""Hostile audit C: cheap rerun of part of code_C/spiral_pencil_fem.py (constructor_C.md section 6).

Runs the half-space validation (n=24) and P1, P2, P5 on the coarse mesh (n=32) with the constructor's run_case,
for comparison with code_C/output_pencil.txt.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B rerun_pencil_cheap.py > rerun_pencil_cheap.out
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_C"))
import numpy as np  # noqa: E402

import spiral_pencil_fem as spf  # noqa: E402

if __name__ == "__main__":
    spf.run_case("half-space (validation)", lambda x: 0.0 * x, 0.8, 24, sigma=2.0, k=24,
                 exact=[e for e in spf.hemisphere_exact(0.8) if e.real < 4.6], psi_min=0.0)
    for name, psi, beta, pmin in [
        ("P1: psi=0.3+0.5cos(2x)", lambda x: 0.3 + 0.5 * np.cos(2 * x), 0.8, -0.2),
        ("P2: psi=0.5cos(x) (rotating tilt)", lambda x: 0.5 * np.cos(x), 0.8, -0.5),
        ("P5: psi=1+0.3cos(2x) (pointed, |beta|>1 but |beta| m_X<1)", lambda x: 1.0 + 0.3 * np.cos(2 * x), 1.15, 0.7),
    ]:
        spf.run_case(name, psi, beta, 32, sigma=3.0, k=30, psi_min=pmin)
