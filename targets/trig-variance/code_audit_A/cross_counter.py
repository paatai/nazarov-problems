"""Same fields, two counters: my crossed-triangle counter (tri_count.py) and the constructor's marching-squares counter
(code_A/nodal_count.py, imported from a copy outside the repository so that nothing is written into code_A/).

The two counters see the same samples (grid nodes and cell centres). They can differ only on cells whose four corners
have one sign and whose centre has the other: the piecewise-linear interpolant then has a small closed curve around the
centre, which tri_count counts and marching squares ignores. So count_tri - count_ms >= 0 sample by sample.

Usage: python3 cross_counter.py /path/to/copy/of/code_A cube|ball L nsamples gridfactor seed
"""
import sys

sys.dont_write_bytecode = True
import numpy as np

sys.path.insert(0, sys.argv[1])
from nodal_count import count_components as count_ms  # noqa: E402
from tri_count import count_components as count_tri  # noqa: E402
from mc_audit import half_set  # noqa: E402
from resolution_check import values  # noqa: E402

if __name__ == "__main__":
    cutoff, L, ns, g, seed = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    rng = np.random.default_rng(seed)
    ks = half_set(L, cutoff)
    n = g * L
    d = []
    lone = 0
    for _ in range(ns):
        a = rng.standard_normal(len(ks))
        b = rng.standard_normal(len(ks))
        c = np.concatenate([[rng.standard_normal() / np.sqrt(2)], a - 1j * b])
        V, C = values(L, cutoff, (ks, c), n)
        t, m = count_tri(V, C), count_ms(V, C)
        d.append(t - m)
        s = V > 0
        corners_same = (s == np.roll(s, -1, 0)) & (s == np.roll(s, -1, 1)) & (s == np.roll(np.roll(s, -1, 0), -1, 1))
        lone += int((corners_same & ((C > 0) != s)).sum())
    d = np.array(d)
    line = (f"cutoff={cutoff} L={L} n={n} samples={ns} seed={seed}: frac(tri != ms)={np.mean(d != 0):.4f} "
            f"min(tri-ms)={d.min()} max(tri-ms)={d.max()} mean(tri-ms)={d.mean():+.4f} lone-centre cells={lone}")
    print(line)
    open("out/cross_counter.txt", "a").write(line + "\n")
