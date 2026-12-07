import numpy as np
from winding_lp import winding_lp
from rouche_lp import disc_grid
for name, L in [("grid21", disc_grid(16)), ("real16", np.linspace(-1,1,16)+0j), ("grid37", disc_grid(36))]:
    n = len(L)
    for r in [0.5, 1.0, 2.0]:
        for N in [n-1, n]:
            t, m = winding_lp(L, r, N)
            print(name, n, r, N, "t*=", t, "margin=", m)
