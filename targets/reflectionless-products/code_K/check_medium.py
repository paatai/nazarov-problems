"""Constructor K, scratch numerics (evidence only): ratios inside the medium.

For one atom W plus n equal particles, and for J's Cantor scheme (K particles per slab, one atom per hole),
print the minimal ratio gap/((c_r+c_{r+1})/2) over gaps between two medium particles, and over gaps
adjacent to an atom.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
from qmin import scheme, build  # noqa: E402
from dg_test import solve, ratios  # noqa: E402

if __name__ == "__main__":
    for b in [0.3, 0.8, 0.97]:
        for W in [0.5, 0.1]:
            n = 300
            c = np.array([W] + [(1.0 - W) / n] * n)
            q, cc, gn = solve(c, b)
            r = ratios(q, cc)
            med = r[1:-1]
            print(f"beta={b} atom {W} + {n}: medium-medium min ratio={med.min():.4f} "
                  f"atom gaps {r[0]:.4f},{r[-1]:.4f}", flush=True)
        for L in [3, 4]:
            ints, holes = scheme(L, 0.5)
            s, c, kind = build(ints, holes, 12)
            q, cc, gn = solve(c, b)
            r = ratios(q, cc)
            kk = np.asarray(kind)
            both_med = (kk == kk[0] * 0 + kk.min()) if False else None
            # kind: as in code_J (0 = slab particle, 1 = hole atom) -- determine from weights instead
            is_atom = cc > 1.5 * np.median(cc)
            mm = (~is_atom) & (~np.roll(is_atom, -1))
            print(f"beta={b} Cantor L={L}: medium-medium min ratio={r[mm].min():.4f}, "
                  f"atom-adjacent min ratio={r[~mm].min():.4f}", flush=True)
