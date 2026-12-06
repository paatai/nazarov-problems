"""Experiment 4: loop saddles in the REAL Gaussian entire function (real xi_k ~ N(0,1)).

By the symmetry z -> conj z, a real critical point x with q=(f'/f)'(x) > 1 is a saddle whose
descending directions are vertical, and its two descending separatrices are mirror images.
If the upper one ends at a REAL zero a, the lower one ends at conj(a) = a: LOOP SADDLE at a.
Any example found is a real polynomial g with a robust loop saddle; the complex GEF is
C^2-close to g on a disc with positive probability, so loop saddles have positive intensity.

Also: a non-real saddle s (Im s > 0) whose two descending separatrices end at two REAL zeros
a != b gives, with conj(s), a DOUBLE EDGE {a,b}; ending at the same real zero gives two loops.
"""
import sys
import numpy as np
from gefpoly import Poly

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NSAMP = int(sys.argv[2]) if len(sys.argv) > 2 else 40
N = 160
X = 3.5   # real window for saddles
RMAX = 7.5

tot_real_sad_qpos = 0
loops = 0
inconclusive = 0
examples = []
for it in range(NSAMP):
    xi = rng.standard_normal(N)
    P = Poly(xi)
    crit = P.real_crit(-X, X)
    for x in crit:
        q = P.q(x + 0j).real
        if q <= 1:
            continue
        tot_real_sad_qpos += 1
        path, st, a = P.trace_desc(x + 1e-7j, rmax=RMAX)
        if st != 'zero':
            inconclusive += 1
            continue
        if abs(a.imag) < 1e-7:
            loops += 1
            examples.append((it, x, q, a.real))
            print(f"sample {it}: real saddle x={x:.6f} q={q:.4f}: upper separatrix -> REAL zero {a.real:.6f}  => LOOP SADDLE", flush=True)
print(f"real saddles with q>1: {tot_real_sad_qpos}, loops: {loops}, inconclusive: {inconclusive}")
np.save(f'exp4_examples_seed{sys.argv[1] if len(sys.argv) > 1 else 1}.npy', np.array(examples))
