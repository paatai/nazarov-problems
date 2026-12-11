"""Constructor L, scratch numerics (evidence only).

Checks of L.10(iii) and L.10' on configurations with adjacent atoms and with arbitrary real weights:
records min over gaps of gap / (kappa_beta^2 (c_r + c_{r+1})) (L.10' predicts >= 1), and for weights in mZ the min over
atom-atom gaps of gap / (2 kappa_beta^2 max(W, W')) (L.10(iii) predicts >= 1).
"""
import sys
import numpy as np
from med_adversarial import equilibrium, gaps


def check(parts, b):
    c = np.array(parts, dtype=float)
    c = c / c.sum()
    kb = (1 - b) ** (1 / b)
    q, gn = equilibrium(parts, b)
    g = gaps(q)
    n = len(c)
    dg = min(g[i] / (kb ** 2 * (c[i] + c[(i + 1) % n])) for i in range(n))
    aa = np.nan
    if all(float(x).is_integer() for x in parts):
        unit = min(parts) == 1
        cand = [g[i] / (2 * kb ** 2 * max(c[i], c[(i + 1) % n])) for i in range(n)
                if parts[i] > 1 and parts[(i + 1) % n] > 1]
        if cand:
            aa = min(cand)
    return dg, aa, gn


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    pats = [("[1000,2,1]x16", [1000, 2, 1] * 16), ("[1000,1000,1]x16", [1000, 1000, 1] * 16),
            ("[1000,2]x20", [1000, 2] * 20), ("[2,3]x30", [2, 3] * 30),
            ("[4096,2,2,2,1]x8", [4096, 2, 2, 2, 1] * 8)]
    for s in range(2):
        pats.append((f"40 adjacent dyadic atoms (seed {s})", [int(2 ** x) for x in rng.integers(1, 13, size=40)]))
    for s in range(3):
        pats.append((f"60 real weights e^(+-6) (seed {s})", list(np.exp(rng.uniform(-6, 6, 60)))))
    for b in [0.3, 0.5, 0.9]:
        for name, parts in pats:
            dg, aa, gn = check(parts, b)
            print(f"beta={b} {name}: min gap/(kb^2(c_r+c_r+1))={dg:.4f}  min atom-atom gap/(2kb^2 maxW)={aa:.4f}  "
                  f"residual={gn:.1e}", flush=True)
