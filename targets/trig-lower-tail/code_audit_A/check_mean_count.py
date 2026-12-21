"""Hostile audit of targets/trig-lower-tail/constructor_A.md: independent estimate of E N(f_L)/V_L for m = 2 (evidence only).

N(f_L) is counted as the number of closed curves of the dual-consistent marching-squares approximation of {f_L = 0}
(level_components of check_morse_kacrice.py), a different method from the nodal-domain count of code_A/numerics_m2.py.
"""
import numpy as np
from check_morse_kacrice import half_lattice, sample, grid_eval, level_components

TWO_PI = 2.0 * np.pi

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    print("m=2: body, L, D, samples, grid, mean N/V_L, sd(N/V_L)*sqrt(V_L)")
    for body in ("cube", "ball"):
        for L, S in ((5.0, 60), (8.0, 40), (12.0, 24)):
            _, D = half_lattice(L, body)
            G = 32 * int(np.ceil(L))
            V = (TWO_PI * L) ** 2
            vals = []
            for _ in range(S):
                coef = sample(L, body, rng)
                F, _, _ = grid_eval(coef, G)
                vals.append(level_components(F) / V)
            vals = np.array(vals)
            print("  %-4s L=%4.1f D=%4d S=%3d G=%4d  mean=%.5f  sd*sqrt(V)=%.4f" % (body, L, D, S, G, vals.mean(), vals.std(ddof=1) * np.sqrt(V)))
