"""Count the exp5 grid and how many designs reach the separatrix trace (no tracing here)."""
import numpy as np
from exp5_threefold import design, make

total = traced = 0
for xm in [0.3, 0.4, 0.5, 0.6, 0.7]:
    for xs in np.arange(xm + 0.05, 1.3, 0.05):
        for x2 in np.arange(xs + 0.05, 1.8, 0.05):
            total += 1
            A, B, C = design(xm, xs, x2)
            ls = make(A, B, C)
            s = ls.newton(xs + 0j)
            cs = ls.classify(s)
            if cs['kind'] != 'saddle' or abs(cs['q'].imag) > 1e-9 or cs['q'].real < 1:
                continue
            traced += 1
print('grid points', total, 'designs traced', traced)
