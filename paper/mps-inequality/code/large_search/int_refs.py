"""Integer references for Table 4: optimise rho({0,...,N-1}, a) over a for N = 192, 256, 384, 512.

Uses the FFT optimiser fft_opt.optimise (written for the hostile audit) with its three starts (Hardy profile,
all ones, Hardy profile with random phases), and stores the best coefficients in configs/int_N*.txt
("lambda Re(a) Im(a)" per line), so that verify_free.py can recompute the values with the quadrature of core.py.

usage: OMP_NUM_THREADS=1 python3 -u int_refs.py > int_refs.txt
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fft_opt import hardy, optimise  # noqa: E402

if __name__ == "__main__":
    rng = np.random.default_rng(77)
    os.makedirs(os.path.join(HERE, "configs"), exist_ok=True)
    for N in (192, 256, 384, 512):
        k = np.arange(N)
        K = max(4096, 16 * N)
        h = hardy(N)
        best = (np.inf, None, None)
        for name, a0 in [("hardy", h), ("ones", np.ones(N)), ("hardy-rand", h * np.exp(0.3j * rng.normal(size=N)))]:
            r, a = optimise(k, 1, a0.astype(complex), K)
            if r < best[0]:
                best = (r, name, a)
        r, name, a = best
        a = a / np.abs(a).max()
        with open(os.path.join(HERE, "configs", "int_N%d.txt" % N), "w") as fh:
            fh.write("# N=%d  Lambda={0,...,N-1}  source=int_refs.py (start %s)  fft_value=%.6f\n" % (N, name, r))
            fh.write("# lambda  Re(a)  Im(a)\n")
            for lam, c in zip(k, a):
                fh.write("%d %.12f %.12f\n" % (lam, c.real, c.imag))
        print("integer N=%4d  FFT value %.6f (start %s)" % (N, r, name), flush=True)
